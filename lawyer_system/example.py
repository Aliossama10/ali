"""
Example usage of the Lawyer Management System.
مثال على استخدام نظام إدارة المحامين
"""

from datetime import datetime, date, timedelta

from lawyer_system import (
    init_db,
    get_session,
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
)
from lawyer_system.models import (
    LawyerSpecialization,
    CaseType,
    CaseStatus,
    CourtType,
    SessionResult,
    AppointmentType,
    DocumentType,
    InvoiceStatus,
    PaymentMethod,
    ExpenseCategory,
)


def main():
    # Initialize database (uses SQLite by default)
    init_db("sqlite:///lawyer_system_example.db", echo=False)
    session = get_session()

    # ── Create a Lawyer ──
    lawyer = Lawyer(
        first_name="أحمد",
        last_name="محمد",
        email="ahmed@lawfirm.com",
        phone="01001234567",
        bar_number="12345",
        national_id="29001011234567",
        specialization=LawyerSpecialization.CRIMINAL,
        years_of_experience=15,
        hourly_rate=500.0,
        office_address="123 شارع التحرير، القاهرة",
        bio="محامي جنائي متخصص في القضايا الجنائية والمدنية",
    )
    session.add(lawyer)

    # ── Create a Client ──
    client = Client(
        first_name="محمد",
        last_name="علي",
        email="mohamed@email.com",
        phone="01112345678",
        national_id="29501011234567",
        address="456 شارع الهرم، الجيزة",
        city="الجيزة",
        occupation="مهندس",
    )
    session.add(client)
    session.flush()  # Get IDs assigned

    # ── Create a Case ──
    case = Case(
        case_number="2024/1234",
        title="قضية نزاع ملكية عقارية",
        description="نزاع حول ملكية قطعة أرض في المعادي",
        case_type=CaseType.REAL_ESTATE,
        status=CaseStatus.IN_PROGRESS,
        court_name="محكمة جنوب القاهرة الابتدائية",
        court_type=CourtType.FIRST_INSTANCE,
        court_circuit="الدائرة 5 مدني",
        judge_name="المستشار / خالد عبدالله",
        opponent_name="سمير حسن",
        opponent_lawyer="الأستاذ / عمر فاروق",
        filing_date=date(2024, 1, 15),
        next_session_date=date(2024, 3, 20),
        priority="high",
        estimated_value=2000000.0,
        agreed_fees=50000.0,
        client_id=client.id,
    )
    session.add(case)
    session.flush()

    # ── Assign Lawyer to Case ──
    assignment = CaseAssignment(
        lawyer_id=lawyer.id,
        case_id=case.id,
        role="lead",
    )
    session.add(assignment)

    # ── Add Court Session ──
    court_session = CourtSession(
        case_id=case.id,
        session_date=datetime(2024, 2, 15, 10, 0),
        court_room="قاعة 3",
        judge_name="المستشار / خالد عبدالله",
        session_type="أولى",
        result=SessionResult.ADJOURNED,
        next_session_date=date(2024, 3, 20),
        summary="تم تأجيل الجلسة لحضور الخبير العقاري",
        requests_made="طلب ندب خبير عقاري",
        attended=True,
    )
    session.add(court_session)

    # ── Add Appointment ──
    appointment = Appointment(
        lawyer_id=lawyer.id,
        client_id=client.id,
        case_id=case.id,
        appointment_type=AppointmentType.CONSULTATION,
        scheduled_at=datetime(2024, 3, 10, 14, 0),
        duration_minutes=60,
        location="مكتب المحاماة",
        subject="مراجعة مستندات القضية",
    )
    session.add(appointment)

    # ── Add Document ──
    document = Document(
        title="توكيل رسمي عام",
        document_type=DocumentType.POWER_OF_ATTORNEY,
        file_path="/documents/power_of_attorney_001.pdf",
        description="توكيل رسمي عام للتقاضي أمام جميع المحاكم",
        document_date=date(2024, 1, 10),
        case_id=case.id,
        client_id=client.id,
        uploaded_by_id=lawyer.id,
    )
    session.add(document)

    # ── Create Invoice ──
    invoice = Invoice(
        invoice_number="INV-2024-001",
        client_id=client.id,
        case_id=case.id,
        amount=50000.0,
        tax_amount=7000.0,
        discount=0.0,
        total_amount=57000.0,
        status=InvoiceStatus.SENT,
        due_date=date(2024, 2, 15),
        description="أتعاب قضية نزاع ملكية عقارية",
    )
    session.add(invoice)
    session.flush()

    # ── Record Payment ──
    payment = Payment(
        invoice_id=invoice.id,
        amount=30000.0,
        payment_date=date(2024, 1, 20),
        payment_method=PaymentMethod.BANK_TRANSFER,
        reference_number="TXN-123456",
        notes="دفعة أولى",
    )
    session.add(payment)

    # ── Add Legal Note ──
    note = LegalNote(
        case_id=case.id,
        author_id=lawyer.id,
        title="ملاحظة حول مستندات الملكية",
        content="يجب مراجعة عقد البيع الابتدائي والتأكد من صحة التوقيعات",
        is_private=False,
    )
    session.add(note)

    # ── Record Expense ──
    expense = Expense(
        case_id=case.id,
        category=ExpenseCategory.COURT_FEES,
        amount=500.0,
        description="رسوم رفع الدعوى",
        expense_date=date(2024, 1, 15),
        is_billable=True,
    )
    session.add(expense)

    # ── Commit everything ──
    session.commit()

    # ── Query and display ──
    print("=" * 60)
    print("  Lawyer Management System - Example Data")
    print("=" * 60)

    print(f"\nLawyer: {lawyer.full_name}")
    print(f"  Specialization: {lawyer.specialization.value}")
    print(f"  Bar Number: {lawyer.bar_number}")
    print(f"  Active Cases: {lawyer.active_cases_count}")

    print(f"\nClient: {client.full_name}")
    print(f"  Phone: {client.phone}")

    print(f"\nCase: {case.title}")
    print(f"  Number: {case.case_number}")
    print(f"  Status: {case.status.value}")
    print(f"  Court: {case.court_name}")
    print(f"  Assigned Lawyers: {[l.full_name for l in case.assigned_lawyers]}")
    print(f"  Total Expenses: {case.total_expenses}")
    print(f"  Total Paid: {case.total_paid}")

    print(f"\nInvoice: {invoice.invoice_number}")
    print(f"  Total: {invoice.total_amount}")
    print(f"  Paid: {invoice.amount_paid}")
    print(f"  Balance Due: {invoice.balance_due}")
    print(f"  Fully Paid: {invoice.is_fully_paid}")

    print("\nDone!")
    session.close()


if __name__ == "__main__":
    main()
