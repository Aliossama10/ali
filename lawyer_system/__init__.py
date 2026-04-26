"""
Lawyer Management System - نظام إدارة المحامين
A complete management system for law firms and lawyers.
"""

from lawyer_system.database import init_db, get_session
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
)

__version__ = "1.0.0"
__all__ = [
    "init_db",
    "get_session",
    "Lawyer",
    "Client",
    "Case",
    "CaseAssignment",
    "CourtSession",
    "Appointment",
    "Document",
    "Invoice",
    "Payment",
    "LegalNote",
    "Expense",
]
