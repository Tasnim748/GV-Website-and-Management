---
trigger: always_on
---

Here is the **Business Requirements Document (BRD)** for the Greenvill Outdoors (GV) Unified Management System.

**From:** Operations Manager, Greenvill Outdoors

**To:** Engineering & Development Team

**Date:** January 10, 2026

**Subject:** Requirements for Unified Website, ERP, and CRM System

---

### 1. Project Overview & Vision

We are currently managing our venue (Turf, Pool, Natural Field, and Party Area) using disjointed methods. This leads to double-booking risks and inefficiency.

We need a **single, unified web platform** that serves two distinct purposes:

1. **For Customers:** A premium, high-speed website to explore our facilities, view galleries, and book slots or events.
2. **For Staff (Internal):** A central dashboard to manage booking schedules, approve requests, track payments, and manage customer relationships.

---

### 2. Public Website Requirements (The "Storefront")

The public side must be visually engaging and mobile-responsive. It is our primary marketing tool.

* **Landing Page:**
* Must feature a high-quality "Hero" section with video or image sliders showcasing the vibe of the venue.
* Smooth animations for text and images to give a premium feel.
* Clear "Call to Action" buttons leading to booking sections.


* **Facility Showcase:**
* Dedicated sections describing the **Natural Field**, **Artificial Football Turf**, **Swimming Pool**, and **Party Shades**.
* Pricing and capacity details must be clearly visible.


* **The "Open" Gallery:**
* A rich media gallery accessible to anyone (no login required).
* Images should be categorized (e.g., "Weddings," "Corporate Events," "Turf Matches").
* Each image should support a caption/description to tell a story about the event.


* **Informational Pages:**
* "About Us" (Our story, vision).
* "Contact Us" (Map, Phone, Email, Quick Inquiry Form).



---

### 3. Booking & Reservation Logic (The "Core Business")

We have two distinct business models that the system must handle separately:

#### **A. Hourly Rentals (High Frequency, Low Touch)**

* **Applies to:** Artificial Football Turf, Swimming Pool.
* **User Experience:**
* Customers select a **Service** (e.g., "Turf 5-A-Side") and a **Date**.
* The system must instantly show **Available Time Slots** for that specific date.
* Customers select a slot and submit a booking request.


* **Constraint:** The system **must** prevent double-booking. If 5:00 PM - 6:00 PM is taken, no one else can select it.

#### **B. Event Rentals (Low Frequency, High Touch)**

* **Applies to:** Natural Field, Full Venue (Weddings, Corporate Programs).
* **User Experience:**
* These are not instant bookings. They are "Inquiries."
* Customers fill out a detailed form: *Event Type, Expected Guest Count, Catering Requirements, Preferred Dates*.
* Submission triggers a "Pending Review" status.



---

### 4. Customer Portal (My Account)

Once a user registers and logs in, they should have a personal dashboard.

* **Booking History:** A clear list of all their past and upcoming bookings.
* **Status Tracking:** Visual indicators for their booking status (e.g., *Pending Approval*, *Approved*, *Confirmed*, *Completed*, *Cancelled*).
* **Financial Transparency:**
* View "Total Amount Agreed."
* View "Amount Paid" and "Amount Due."
* View "Payment Deadlines" set by the admin.



---

### 5. Internal Administration (ERP & CRM)

This is the back-office tool for me and the staff to run operations.

* **Centralized Calendar:** A master view showing who is utilizing which facility at any given time.
* **Booking Management Workflow:**
* **Inquiry Review:** Admin views "Pending" event requests.
* **Approval & Pricing:** Admin approves the request and manually sets the "Total Cost" (since events often have custom pricing).
* **Milestone Setting:** Admin creates payment milestones (e.g., *"Pay 50% Advance by Jan 15th"*).
* **Payment Recording:** When we receive cash or bank transfer, Admin manually marks a milestone as "Paid."


* **Customer Database (CRM):**
* Quickly look up a customer by phone number or name.
* View their entire history (Total spend, frequency of visits, reliability).



---

### 6. Non-Functional Requirements

* **Performance:** The booking slots must load instantly. We cannot have customers waiting for the calendar to refresh.
* **Mobile First:** 80% of our customers will book via smartphone. The interface (especially the calendar) must be touch-friendly.
* **Simplicity:** The admin panel should not look like a spaceship. It needs to be clean and intuitive for non-technical staff.

---

**Summary for the Team:**
Build a system that makes the customer feel special and makes our operations chaos-free. Start with the "Happy Path" of a customer booking a Turf slot and an Admin approving it. We will expand from there.