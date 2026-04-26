"""
Complete data models for the Lawyer Management System.
نماذج البيانات الكاملة لنظام إدارة المحامين

Models:
    - Lawyer: المحامي
    - Client: العميل / الموكل
    - Case: القضية
    - CaseAssignment: تعيين محامي للقضية
    - CourtSession: جلسة المحكمة
    - Appointment: الموعد
    - Document: المستند
    - Invoice: الفاتورة
    - Payment: الدفعة
    - LegalNote: الملاحظة القانونية
    - Expense: المصروفات
"""

import enum
from datetime import datetime, date
from typing import Optional, List

from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Float,
    Boolean,
    Date,
    DateTime,
    Enum,
    ForeignKey,
    Table,
)
from sqlalchemy.orm import relationship

from lawyer_system.database import Base


# ──────────────────────────────────────────────
#  Enums
# ──────────────────────────────────────────────


class LawyerSpecialization(str, enum.Enum):
    """تخصصات المحامي"""
    CRIMINAL = "criminal"            # جنائي
    CIVIL = "civil"                  # مدني
    FAMILY = "family"                # أحوال شخصية
    COMMERCIAL = "commercial"        # تجاري
    LABOR = "labor"                  # عمالي
    REAL_ESTATE = "real_estate"      # عقاري
    TAX = "tax"                      # ضريبي
    ADMINISTRATIVE = "administrative"  # إداري
    INTERNATIONAL = "international"  # دولي
    INTELLECTUAL_PROPERTY = "intellectual_property"  # ملكية فكرية
    CORPORATE = "corporate"          # شركات
    BANKING = "banking"              # مصرفي
    INSURANCE = "insurance"          # تأمين
    MILITARY = "military"            # عسكري
    OTHER = "other"                  # أخرى


class CaseStatus(str, enum.Enum):
    """حالة القضية"""
    OPEN = "open"                    # مفتوحة
    IN_PROGRESS = "in_progress"      # قيد التنفيذ
    PENDING_COURT = "pending_court"  # في انتظار الجلسة
    ADJOURNED = "adjourned"          # مؤجلة
    SETTLED = "settled"              # تمت التسوية
    WON = "won"                      # مكسوبة
    LOST = "lost"                    # خاسرة
    APPEALED = "appealed"            # مستأنفة
    CLOSED = "closed"                # مغلقة
    ARCHIVED = "archived"            # مؤرشفة


class CaseType(str, enum.Enum):
    """نوع القضية"""
    CRIMINAL = "criminal"            # جنائي
    CIVIL = "civil"                  # مدني
    FAMILY = "family"                # أحوال شخصية
    COMMERCIAL = "commercial"        # تجاري
    LABOR = "labor"                  # عمالي
    ADMINISTRATIVE = "administrative"  # إداري
    REAL_ESTATE = "real_estate"      # عقاري
    CONSTITUTIONAL = "constitutional"  # دستوري
    MILITARY = "military"            # عسكري
    OTHER = "other"                  # أخرى


class CourtType(str, enum.Enum):
    """نوع المحكمة"""
    FIRST_INSTANCE = "first_instance"      # محكمة أول درجة
    APPEAL = "appeal"                       # محكمة استئناف
    CASSATION = "cassation"                 # محكمة النقض
    CONSTITUTIONAL = "constitutional"       # المحكمة الدستورية
    ECONOMIC = "economic"                   # المحكمة الاقتصادية
    FAMILY = "family"                       # محكمة الأسرة
    MILITARY = "military"                   # المحكمة العسكرية
    ADMINISTRATIVE = "administrative"       # المحكمة الإدارية
    OTHER = "other"


class SessionResult(str, enum.Enum):
    """نتيجة الجلسة"""
    ADJOURNED = "adjourned"          # مؤجلة
    JUDGMENT_ISSUED = "judgment_issued"  # صدر حكم
    SETTLED = "settled"              # تسوية
    DISMISSED = "dismissed"          # رفض
    WITHDRAWN = "withdrawn"          # سحب
    PENDING = "pending"              # معلقة
    OTHER = "other"


class AppointmentType(str, enum.Enum):
    """نوع الموعد"""
    CONSULTATION = "consultation"    # استشارة
    COURT_SESSION = "court_session"  # جلسة محكمة
    MEETING = "meeting"              # اجتماع
    FOLLOW_UP = "follow_up"          # متابعة
    CONTRACT_SIGNING = "contract_signing"  # توقيع عقد
    MEDIATION = "mediation"          # وساطة
    OTHER = "other"


class AppointmentStatus(str, enum.Enum):
    """حالة الموعد"""
    SCHEDULED = "scheduled"          # مجدول
    CONFIRMED = "confirmed"          # مؤكد
    COMPLETED = "completed"          # مكتمل
    CANCELLED = "cancelled"          # ملغي
    NO_SHOW = "no_show"              # لم يحضر
    RESCHEDULED = "rescheduled"      # أعيد جدولته


class DocumentType(str, enum.Enum):
    """نوع المستند"""
    CONTRACT = "contract"            # عقد
    POWER_OF_ATTORNEY = "power_of_attorney"  # توكيل
    COURT_RULING = "court_ruling"    # حكم محكمة
    LAWSUIT = "lawsuit"              # صحيفة دعوى
    MEMORANDUM = "memorandum"        # مذكرة
    EVIDENCE = "evidence"            # دليل / مستند إثبات
    CORRESPONDENCE = "correspondence"  # مراسلة
    APPEAL = "appeal"                # طعن / استئناف
    SETTLEMENT = "settlement"        # تسوية
    ID_DOCUMENT = "id_document"      # مستند هوية
    FINANCIAL = "financial"          # مالي
    OTHER = "other"


class InvoiceStatus(str, enum.Enum):
    """حالة الفاتورة"""
    DRAFT = "draft"                  # مسودة
    SENT = "sent"                    # مرسلة
    PAID = "paid"                    # مدفوعة
    PARTIALLY_PAID = "partially_paid"  # مدفوعة جزئيا
    OVERDUE = "overdue"              # متأخرة
    CANCELLED = "cancelled"          # ملغاة


class PaymentMethod(str, enum.Enum):
    """طريقة الدفع"""
    CASH = "cash"                    # نقدي
    BANK_TRANSFER = "bank_transfer"  # تحويل بنكي
    CHECK = "check"                  # شيك
    CREDIT_CARD = "credit_card"      # بطاقة ائتمان
    ONLINE = "online"                # إلكتروني
    OTHER = "other"


class ExpenseCategory(str, enum.Enum):
    """فئة المصروفات"""
    COURT_FEES = "court_fees"        # رسوم محكمة
    TRAVEL = "travel"                # سفر وانتقال
    EXPERT_FEES = "expert_fees"      # أتعاب خبير
    PRINTING = "printing"            # طباعة ونسخ
    COMMUNICATION = "communication"  # اتصالات
    OFFICE = "office"                # مكتب
    NOTARY = "notary"                # توثيق
    TRANSLATION = "translation"      # ترجمة
    OTHER = "other"


# ──────────────────────────────────────────────
#  Models
# ──────────────────────────────────────────────


class Lawyer(Base):
    """
    نموذج المحامي
    Represents a lawyer / attorney in the system.
    """
    __tablename__ = "lawyers"

    id = Column(Integer, primary_key=True, autoincrement=True)
    first_name = Column(String(100), nullable=False)           # الاسم الأول
    last_name = Column(String(100), nullable=False)            # اسم العائلة
    email = Column(String(255), unique=True, nullable=False)   # البريد الإلكتروني
    phone = Column(String(20), nullable=True)                  # رقم الهاتف
    secondary_phone = Column(String(20), nullable=True)        # رقم هاتف ثانوي
    bar_number = Column(String(50), unique=True, nullable=False)  # رقم القيد بالنقابة
    national_id = Column(String(20), nullable=True)            # الرقم القومي
    specialization = Column(
        Enum(LawyerSpecialization), default=LawyerSpecialization.OTHER
    )
    years_of_experience = Column(Integer, default=0)           # سنوات الخبرة
    hourly_rate = Column(Float, nullable=True)                 # سعر الساعة
    office_address = Column(Text, nullable=True)               # عنوان المكتب
    bio = Column(Text, nullable=True)                          # نبذة
    is_active = Column(Boolean, default=True)                  # نشط
    license_date = Column(Date, nullable=True)                 # تاريخ الترخيص
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    case_assignments = relationship("CaseAssignment", back_populates="lawyer")
    appointments = relationship("Appointment", back_populates="lawyer")
    documents = relationship("Document", back_populates="uploaded_by_lawyer")
    notes = relationship("LegalNote", back_populates="author")

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"

    @property
    def active_cases_count(self) -> int:
        return sum(
            1 for a in self.case_assignments
            if a.case.status in (CaseStatus.OPEN, CaseStatus.IN_PROGRESS, CaseStatus.PENDING_COURT)
        )

    def __repr__(self):
        return f"<Lawyer(id={self.id}, name='{self.full_name}', bar={self.bar_number})>"


class Client(Base):
    """
    نموذج العميل / الموكل
    Represents a client in the system.
    """
    __tablename__ = "clients"

    id = Column(Integer, primary_key=True, autoincrement=True)
    first_name = Column(String(100), nullable=False)           # الاسم الأول
    last_name = Column(String(100), nullable=False)            # اسم العائلة
    email = Column(String(255), nullable=True)                 # البريد الإلكتروني
    phone = Column(String(20), nullable=False)                 # رقم الهاتف
    secondary_phone = Column(String(20), nullable=True)        # رقم هاتف ثانوي
    national_id = Column(String(20), unique=True, nullable=True)  # الرقم القومي
    address = Column(Text, nullable=True)                      # العنوان
    city = Column(String(100), nullable=True)                  # المدينة
    occupation = Column(String(100), nullable=True)            # المهنة
    company_name = Column(String(200), nullable=True)          # اسم الشركة (إن وجد)
    date_of_birth = Column(Date, nullable=True)                # تاريخ الميلاد
    gender = Column(String(10), nullable=True)                 # الجنس
    notes = Column(Text, nullable=True)                        # ملاحظات
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    cases = relationship("Case", back_populates="client")
    appointments = relationship("Appointment", back_populates="client")
    invoices = relationship("Invoice", back_populates="client")
    documents = relationship("Document", back_populates="client")

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"

    def __repr__(self):
        return f"<Client(id={self.id}, name='{self.full_name}')>"


class Case(Base):
    """
    نموذج القضية
    Represents a legal case.
    """
    __tablename__ = "cases"

    id = Column(Integer, primary_key=True, autoincrement=True)
    case_number = Column(String(100), unique=True, nullable=False)  # رقم القضية
    title = Column(String(300), nullable=False)                     # عنوان القضية
    description = Column(Text, nullable=True)                       # وصف القضية
    case_type = Column(Enum(CaseType), nullable=False)              # نوع القضية
    status = Column(Enum(CaseStatus), default=CaseStatus.OPEN)     # حالة القضية
    court_name = Column(String(200), nullable=True)                 # اسم المحكمة
    court_type = Column(Enum(CourtType), nullable=True)             # نوع المحكمة
    court_circuit = Column(String(100), nullable=True)              # الدائرة
    judge_name = Column(String(200), nullable=True)                 # اسم القاضي
    opponent_name = Column(String(200), nullable=True)              # اسم الخصم
    opponent_lawyer = Column(String(200), nullable=True)            # محامي الخصم
    filing_date = Column(Date, nullable=True)                       # تاريخ رفع الدعوى
    next_session_date = Column(Date, nullable=True)                 # تاريخ الجلسة القادمة
    closing_date = Column(Date, nullable=True)                      # تاريخ الإغلاق
    priority = Column(String(20), default="medium")                 # الأولوية
    estimated_value = Column(Float, nullable=True)                  # القيمة التقديرية
    agreed_fees = Column(Float, nullable=True)                      # الأتعاب المتفق عليها
    notes = Column(Text, nullable=True)                             # ملاحظات

    # Foreign Keys
    client_id = Column(Integer, ForeignKey("clients.id"), nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    client = relationship("Client", back_populates="cases")
    assignments = relationship("CaseAssignment", back_populates="case")
    court_sessions = relationship("CourtSession", back_populates="case")
    documents = relationship("Document", back_populates="case")
    invoices = relationship("Invoice", back_populates="case")
    notes_list = relationship("LegalNote", back_populates="case")
    expenses = relationship("Expense", back_populates="case")

    @property
    def assigned_lawyers(self) -> list:
        return [a.lawyer for a in self.assignments]

    @property
    def total_expenses(self) -> float:
        return sum(e.amount for e in self.expenses)

    @property
    def total_paid(self) -> float:
        return sum(
            p.amount for inv in self.invoices for p in inv.payments
        )

    def __repr__(self):
        return f"<Case(id={self.id}, number='{self.case_number}', status={self.status})>"


class CaseAssignment(Base):
    """
    تعيين محامي لقضية
    Links a lawyer to a case with a specific role.
    """
    __tablename__ = "case_assignments"

    id = Column(Integer, primary_key=True, autoincrement=True)
    lawyer_id = Column(Integer, ForeignKey("lawyers.id"), nullable=False)
    case_id = Column(Integer, ForeignKey("cases.id"), nullable=False)
    role = Column(String(100), default="lead")  # lead, assistant, consultant
    assigned_date = Column(Date, default=date.today)
    is_active = Column(Boolean, default=True)
    notes = Column(Text, nullable=True)

    # Relationships
    lawyer = relationship("Lawyer", back_populates="case_assignments")
    case = relationship("Case", back_populates="assignments")

    def __repr__(self):
        return f"<CaseAssignment(lawyer_id={self.lawyer_id}, case_id={self.case_id}, role='{self.role}')>"


class CourtSession(Base):
    """
    نموذج جلسة المحكمة
    Represents a court hearing / session.
    """
    __tablename__ = "court_sessions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    case_id = Column(Integer, ForeignKey("cases.id"), nullable=False)
    session_date = Column(DateTime, nullable=False)             # تاريخ ووقت الجلسة
    court_room = Column(String(100), nullable=True)             # رقم القاعة
    judge_name = Column(String(200), nullable=True)             # اسم القاضي
    session_type = Column(String(100), nullable=True)           # نوع الجلسة
    result = Column(Enum(SessionResult), nullable=True)         # نتيجة الجلسة
    next_session_date = Column(Date, nullable=True)             # تاريخ الجلسة التالية
    summary = Column(Text, nullable=True)                       # ملخص الجلسة
    requests_made = Column(Text, nullable=True)                 # الطلبات المقدمة
    ruling = Column(Text, nullable=True)                        # الحكم / القرار
    attended = Column(Boolean, default=True)                    # تم الحضور
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    case = relationship("Case", back_populates="court_sessions")

    def __repr__(self):
        return f"<CourtSession(id={self.id}, case_id={self.case_id}, date={self.session_date})>"


class Appointment(Base):
    """
    نموذج الموعد
    Represents an appointment between a lawyer and a client.
    """
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True, autoincrement=True)
    lawyer_id = Column(Integer, ForeignKey("lawyers.id"), nullable=False)
    client_id = Column(Integer, ForeignKey("clients.id"), nullable=False)
    case_id = Column(Integer, ForeignKey("cases.id"), nullable=True)
    appointment_type = Column(
        Enum(AppointmentType), default=AppointmentType.CONSULTATION
    )
    status = Column(Enum(AppointmentStatus), default=AppointmentStatus.SCHEDULED)
    scheduled_at = Column(DateTime, nullable=False)             # التاريخ والوقت
    duration_minutes = Column(Integer, default=60)              # المدة بالدقائق
    location = Column(String(300), nullable=True)               # المكان
    subject = Column(String(300), nullable=True)                # الموضوع
    notes = Column(Text, nullable=True)                         # ملاحظات
    reminder_sent = Column(Boolean, default=False)              # تم إرسال تذكير
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    lawyer = relationship("Lawyer", back_populates="appointments")
    client = relationship("Client", back_populates="appointments")

    def __repr__(self):
        return f"<Appointment(id={self.id}, type={self.appointment_type}, date={self.scheduled_at})>"


class Document(Base):
    """
    نموذج المستند
    Represents a document attached to a case or client.
    """
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(300), nullable=False)                 # عنوان المستند
    document_type = Column(Enum(DocumentType), nullable=False)  # نوع المستند
    file_path = Column(String(500), nullable=True)              # مسار الملف
    file_size_kb = Column(Integer, nullable=True)               # حجم الملف
    file_extension = Column(String(10), nullable=True)          # امتداد الملف
    description = Column(Text, nullable=True)                   # وصف
    is_confidential = Column(Boolean, default=False)            # سري
    document_date = Column(Date, nullable=True)                 # تاريخ المستند
    expiry_date = Column(Date, nullable=True)                   # تاريخ الانتهاء

    # Foreign Keys
    case_id = Column(Integer, ForeignKey("cases.id"), nullable=True)
    client_id = Column(Integer, ForeignKey("clients.id"), nullable=True)
    uploaded_by_id = Column(Integer, ForeignKey("lawyers.id"), nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    case = relationship("Case", back_populates="documents")
    client = relationship("Client", back_populates="documents")
    uploaded_by_lawyer = relationship("Lawyer", back_populates="documents")

    def __repr__(self):
        return f"<Document(id={self.id}, title='{self.title}', type={self.document_type})>"


class Invoice(Base):
    """
    نموذج الفاتورة
    Represents an invoice issued to a client.
    """
    __tablename__ = "invoices"

    id = Column(Integer, primary_key=True, autoincrement=True)
    invoice_number = Column(String(50), unique=True, nullable=False)  # رقم الفاتورة
    client_id = Column(Integer, ForeignKey("clients.id"), nullable=False)
    case_id = Column(Integer, ForeignKey("cases.id"), nullable=True)
    amount = Column(Float, nullable=False)                       # المبلغ
    tax_amount = Column(Float, default=0.0)                      # الضريبة
    discount = Column(Float, default=0.0)                        # الخصم
    total_amount = Column(Float, nullable=False)                 # الإجمالي
    status = Column(Enum(InvoiceStatus), default=InvoiceStatus.DRAFT)
    issue_date = Column(Date, default=date.today)                # تاريخ الإصدار
    due_date = Column(Date, nullable=True)                       # تاريخ الاستحقاق
    description = Column(Text, nullable=True)                    # الوصف
    notes = Column(Text, nullable=True)                          # ملاحظات
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    client = relationship("Client", back_populates="invoices")
    case = relationship("Case", back_populates="invoices")
    payments = relationship("Payment", back_populates="invoice")

    @property
    def amount_paid(self) -> float:
        return sum(p.amount for p in self.payments)

    @property
    def balance_due(self) -> float:
        return self.total_amount - self.amount_paid

    @property
    def is_fully_paid(self) -> bool:
        return self.amount_paid >= self.total_amount

    def __repr__(self):
        return f"<Invoice(id={self.id}, number='{self.invoice_number}', total={self.total_amount})>"


class Payment(Base):
    """
    نموذج الدفعة
    Represents a payment made against an invoice.
    """
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, autoincrement=True)
    invoice_id = Column(Integer, ForeignKey("invoices.id"), nullable=False)
    amount = Column(Float, nullable=False)                       # المبلغ المدفوع
    payment_date = Column(Date, default=date.today)              # تاريخ الدفع
    payment_method = Column(
        Enum(PaymentMethod), default=PaymentMethod.CASH
    )
    reference_number = Column(String(100), nullable=True)        # رقم المرجع
    notes = Column(Text, nullable=True)                          # ملاحظات
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    invoice = relationship("Invoice", back_populates="payments")

    def __repr__(self):
        return f"<Payment(id={self.id}, amount={self.amount}, method={self.payment_method})>"


class LegalNote(Base):
    """
    نموذج الملاحظة القانونية
    Represents internal notes on a case by a lawyer.
    """
    __tablename__ = "legal_notes"

    id = Column(Integer, primary_key=True, autoincrement=True)
    case_id = Column(Integer, ForeignKey("cases.id"), nullable=False)
    author_id = Column(Integer, ForeignKey("lawyers.id"), nullable=False)
    title = Column(String(300), nullable=True)                   # عنوان الملاحظة
    content = Column(Text, nullable=False)                       # المحتوى
    is_private = Column(Boolean, default=False)                  # خاصة
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    case = relationship("Case", back_populates="notes_list")
    author = relationship("Lawyer", back_populates="notes")

    def __repr__(self):
        return f"<LegalNote(id={self.id}, case_id={self.case_id}, title='{self.title}')>"


class Expense(Base):
    """
    نموذج المصروفات
    Represents an expense incurred on a case.
    """
    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True, autoincrement=True)
    case_id = Column(Integer, ForeignKey("cases.id"), nullable=False)
    category = Column(Enum(ExpenseCategory), nullable=False)     # الفئة
    amount = Column(Float, nullable=False)                       # المبلغ
    description = Column(Text, nullable=True)                    # الوصف
    expense_date = Column(Date, default=date.today)              # التاريخ
    receipt_path = Column(String(500), nullable=True)            # مسار الإيصال
    is_billable = Column(Boolean, default=True)                  # قابل للفوترة
    notes = Column(Text, nullable=True)                          # ملاحظات
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    case = relationship("Case", back_populates="expenses")

    def __repr__(self):
        return f"<Expense(id={self.id}, category={self.category}, amount={self.amount})>"
