# Software Requirements Specification: Campus Library Management System (CLMS)

## 1. Introduction
### 1.1 Purpose
This document describes the CLMS used by university students and librarians to manage books.
### 1.2 Business Goals
- G1: Reduce manual book issue/return time for librarians.
- G2: Let students find and reserve books online.

## 2. Overall Description
Users: Students, Librarians. The system should be user-friendly and modern.

## 3. Functional Requirements
- REQ-FR-001: The system shall allow a student to search books by title, author, etc.
- REQ-FR-002: The system shall respond to every search within 2 seconds.
- REQ-FR-003: A librarian shall be able to add, edit, delete books and generate reports as needed.
- REQ-FR-004: The customer can reserve a book if it is available.
- REQ-FR-005: The system shall allow a student to borrow up to 3 books at a time.
- REQ-FR-005: Students may borrow up to 5 books for 14 days.
- REQ-FR-006: The system will send reminders to users before the due date.
- REQ-FR-007: The system shall use blockchain to store every borrowing record immutably.
- REQ-FR-008: Fines shall be calculated for late returns.

## 4. Non-Functional Requirements
- REQ-NFR-001: The system shall be fast and secure.
- REQ-NFR-002: Search results shall be displayed within 5 seconds.
- REQ-NFR-003: The system should be available most of the time.
- REQ-NFR-004: The UI must be easy to use.

## 5. Constraints
The system runs on a web browser.