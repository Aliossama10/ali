"""
Tests for the Lawyer Management System.
"""

import pytest
from datetime import datetime, date

from lawyer_system.database import Base, init_db, get_session
from lawyer_system.models import (
    Lawyer,
    Client,
    Case,
    CaseAssignment,
    CourtSession,
    Appointment,
    Document,
    Invoice,
    Payment,
    LegalNote,
    Expense,
    LawyerSpecialization,
    CaseType,
    CaseStatus,
    CourtType,
    SessionResult,
    AppointmentType,
    AppointmentStatus,
    DocumentType,
    InvoiceStatus,
    PaymentMethod,
    ExpenseCategory,
)


@pytest.fixture(autouse=True)
def db_session():
    """Create a fresh in-memory database for each test."""
    engine = init_db("sqlite:///:memory:")
    session = get_session()
    yield session
    session.close()


def _make_lawyer(session, **overrides):
    defaults = dict(
        first_name="أحمد",
        last_name="محمد",
        email="ahmed@test.com",
        phone="01001234567",
        bar_number="BAR-001",
        specialization=LawyerSpecialization.CRIMINAL,
        years_of_experience=10,
    )
    defaults.update(overrides)
    lawyer = Lawyer(**defaults)
    session.add(lawyer)
    session.flush()
    return lawyer


def _make_client(session, **overrides):
    defaults = dict(
        first_name="محمد",
        last_name="علي",
        phone="01112345678",
    )
    defaults.update(overrides)
    client = Client(**defaults)
    session.add(client)
    session.flush()
    return client


def _make_case(session, client_id, **overrides):
    defaults = dict(
        case_number="2024/001",
        title="قضية اختبار",
        case_type=CaseType.CIVIL,
        client_id=client_id,
    )
    defaults.update(overrides)
    case = Case(**defaults)
    session.add(case)
    session.flush()
    return case


# ── Lawyer Tests ──


class TestLawyer:
    def test_create_lawyer(self, db_session):
        lawyer = _make_lawyer(db_session)
        assert lawyer.id is not None
        assert lawyer.full_name == "أحمد محمد"
        assert lawyer.is_active is True

    def test_lawyer_specialization(self, db_session):
        lawyer = _make_lawyer(db_session, specialization=LawyerSpecialization.FAMILY)
        assert lawyer.specialization == LawyerSpecialization.FAMILY

    def test_lawyer_repr(self, db_session):
        lawyer = _make_lawyer(db_session)
        assert "Lawyer" in repr(lawyer)
        assert "BAR-001" in repr(lawyer)


# ── Client Tests ──


class TestClient:
    def test_create_client(self, db_session):
        client = _make_client(db_session)
        assert client.id is not None
        assert client.full_name == "محمد علي"

    def test_client_with_details(self, db_session):
        client = _make_client(
            db_session,
            email="test@test.com",
            city="القاهرة",
            occupation="مهندس",
        )
        assert client.email == "test@test.com"
        assert client.city == "القاهرة"


# ── Case Tests ──


class TestCase:
    def test_create_case(self, db_session):
        client = _make_client(db_session)
        case = _make_case(db_session, client.id)
        assert case.id is not None
        assert case.status == CaseStatus.OPEN
        assert case.client_id == client.id

    def test_case_with_court_info(self, db_session):
        client = _make_client(db_session)
        case = _make_case(
            db_session,
            client.id,
            court_name="محكمة القاهرة",
            court_type=CourtType.FIRST_INSTANCE,
            judge_name="المستشار خالد",
        )
        assert case.court_type == CourtType.FIRST_INSTANCE

    def test_case_assigned_lawyers(self, db_session):
        lawyer = _make_lawyer(db_session)
        client = _make_client(db_session)
        case = _make_case(db_session, client.id)

        assignment = CaseAssignment(
            lawyer_id=lawyer.id, case_id=case.id, role="lead"
        )
        db_session.add(assignment)
        db_session.flush()

        assert len(case.assigned_lawyers) == 1
        assert case.assigned_lawyers[0].id == lawyer.id

    def test_case_total_expenses(self, db_session):
        client = _make_client(db_session)
        case = _make_case(db_session, client.id)

        e1 = Expense(case_id=case.id, category=ExpenseCategory.COURT_FEES, amount=100.0)
        e2 = Expense(case_id=case.id, category=ExpenseCategory.TRAVEL, amount=200.0)
        db_session.add_all([e1, e2])
        db_session.flush()

        assert case.total_expenses == 300.0


# ── Court Session Tests ──


class TestCourtSession:
    def test_create_court_session(self, db_session):
        client = _make_client(db_session)
        case = _make_case(db_session, client.id)

        cs = CourtSession(
            case_id=case.id,
            session_date=datetime(2024, 3, 15, 10, 0),
            court_room="قاعة 1",
            result=SessionResult.ADJOURNED,
            summary="تأجيل للاطلاع",
        )
        db_session.add(cs)
        db_session.flush()

        assert cs.id is not None
        assert cs.result == SessionResult.ADJOURNED
        assert len(case.court_sessions) == 1


# ── Appointment Tests ──


class TestAppointment:
    def test_create_appointment(self, db_session):
        lawyer = _make_lawyer(db_session)
        client = _make_client(db_session)

        appt = Appointment(
            lawyer_id=lawyer.id,
            client_id=client.id,
            appointment_type=AppointmentType.CONSULTATION,
            scheduled_at=datetime(2024, 3, 10, 14, 0),
            duration_minutes=60,
            subject="استشارة قانونية",
        )
        db_session.add(appt)
        db_session.flush()

        assert appt.id is not None
        assert appt.status == AppointmentStatus.SCHEDULED


# ── Document Tests ──


class TestDocument:
    def test_create_document(self, db_session):
        client = _make_client(db_session)
        case = _make_case(db_session, client.id)

        doc = Document(
            title="عقد بيع",
            document_type=DocumentType.CONTRACT,
            case_id=case.id,
            client_id=client.id,
        )
        db_session.add(doc)
        db_session.flush()

        assert doc.id is not None
        assert len(case.documents) == 1


# ── Invoice and Payment Tests ──


class TestInvoicePayment:
    def test_create_invoice(self, db_session):
        client = _make_client(db_session)
        invoice = Invoice(
            invoice_number="INV-001",
            client_id=client.id,
            amount=10000.0,
            total_amount=10000.0,
        )
        db_session.add(invoice)
        db_session.flush()

        assert invoice.id is not None
        assert invoice.status == InvoiceStatus.DRAFT

    def test_invoice_payment_tracking(self, db_session):
        client = _make_client(db_session)
        invoice = Invoice(
            invoice_number="INV-002",
            client_id=client.id,
            amount=10000.0,
            total_amount=10000.0,
        )
        db_session.add(invoice)
        db_session.flush()

        p1 = Payment(invoice_id=invoice.id, amount=4000.0, payment_method=PaymentMethod.CASH)
        p2 = Payment(invoice_id=invoice.id, amount=6000.0, payment_method=PaymentMethod.BANK_TRANSFER)
        db_session.add_all([p1, p2])
        db_session.flush()

        assert invoice.amount_paid == 10000.0
        assert invoice.balance_due == 0.0
        assert invoice.is_fully_paid is True

    def test_invoice_partial_payment(self, db_session):
        client = _make_client(db_session)
        invoice = Invoice(
            invoice_number="INV-003",
            client_id=client.id,
            amount=10000.0,
            total_amount=10000.0,
        )
        db_session.add(invoice)
        db_session.flush()

        p = Payment(invoice_id=invoice.id, amount=3000.0)
        db_session.add(p)
        db_session.flush()

        assert invoice.amount_paid == 3000.0
        assert invoice.balance_due == 7000.0
        assert invoice.is_fully_paid is False


# ── Legal Note Tests ──


class TestLegalNote:
    def test_create_note(self, db_session):
        lawyer = _make_lawyer(db_session)
        client = _make_client(db_session)
        case = _make_case(db_session, client.id)

        note = LegalNote(
            case_id=case.id,
            author_id=lawyer.id,
            title="ملاحظة",
            content="يجب مراجعة العقد",
        )
        db_session.add(note)
        db_session.flush()

        assert note.id is not None
        assert len(case.notes_list) == 1


# ── Expense Tests ──


class TestExpense:
    def test_create_expense(self, db_session):
        client = _make_client(db_session)
        case = _make_case(db_session, client.id)

        expense = Expense(
            case_id=case.id,
            category=ExpenseCategory.COURT_FEES,
            amount=500.0,
            description="رسوم محكمة",
            is_billable=True,
        )
        db_session.add(expense)
        db_session.flush()

        assert expense.id is not None
        assert expense.is_billable is True
