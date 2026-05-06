import streamlit as st
from streamlit.components.v1 import html

# Complete HTML/CSS/JS for CattleCare Veterinary Solution (without login)
CATTLE_CARE_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CattleCare - Veterinary Solution</title>
    <style>
        /* Enhanced Global Styles */
        :root {
            --primary-green: #27ae60;
            --dark-green: #219653;
            --primary-red: #e74c3c;
            --dark-red: #c0392b;
            --primary-blue: #3498db;
            --star-yellow: #f39c12;
            --text-dark: #2c3e50;
            --text-medium: #34495e;
            --text-light: #7f8c8d;
            --bg-light: #f5f5f5;
            --border-color: #ddd;
        }
        
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        
        body {
            background-color: var(--bg-light);
            color: var(--text-dark);
            line-height: 1.6;
        }
        
        .page {
            display: none;
            max-width: 500px;
            margin: 20px auto;
            padding: 25px;
            background: white;
            border-radius: 12px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.08);
            animation: fadeIn 0.3s ease-out;
        }
        
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .page.active {
            display: block;
        }
        
        .logo {
            width: 90px;
            height: 90px;
            object-fit: contain;
            display: block;
            margin: 0 auto 25px;
            border-radius: 50%;
            background-color: #f8f9fa;
            padding: 10px;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        }
        
        h1 {
            text-align: center;
            color: var(--text-dark);
            margin-bottom: 25px;
            font-size: 24px;
        }
        
        h2 {
            color: var(--text-medium);
            font-size: 20px;
            margin-bottom: 15px;
        }
        
        /* Button Styles */
        button {
            cursor: pointer;
            transition: all 0.2s;
            font-weight: 600;
            border-radius: 8px;
            padding: 12px 20px;
            font-size: 16px;
            border: none;
            display: inline-flex;
            align-items: center;
            justify-content: center;
        }
        
        button i {
            margin-right: 8px;
        }
        
        .primary-btn {
            background-color: var(--primary-green);
            color: white;
            width: 100%;
        }
        
        .primary-btn:hover {
            background-color: var(--dark-green);
        }
        
        .secondary-btn {
            background-color: var(--primary-blue);
            color: white;
        }
        
        .secondary-btn:hover {
            background-color: #2980b9;
        }
        
        .danger-btn {
            background-color: var(--primary-red);
            color: white;
        }
        
        .danger-btn:hover {
            background-color: var(--dark-red);
        }
        
        /* Enhanced Doctor Cards */
        .doctor-card {
            border: 1px solid var(--border-color);
            border-radius: 10px;
            padding: 18px;
            margin-bottom: 18px;
            display: flex;
            align-items: center;
            transition: all 0.3s;
            cursor: pointer;
        }
        
        .doctor-card:hover {
            transform: translateY(-3px);
            box-shadow: 0 5px 15px rgba(0,0,0,0.08);
            border-color: var(--primary-green);
        }
        
        .doctor-avatar {
            width: 70px;
            height: 70px;
            border-radius: 50%;
            background-color: #ecf0f1;
            margin-right: 18px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 28px;
            color: var(--text-medium);
            font-weight: bold;
            flex-shrink: 0;
        }
        
        .doctor-info {
            flex: 1;
        }
        
        .doctor-name {
            font-weight: 700;
            margin-bottom: 6px;
            color: var(--text-dark);
            font-size: 18px;
        }
        
        .doctor-specialty {
            color: var(--text-light);
            font-size: 14px;
            margin-bottom: 6px;
        }
        
        .doctor-rating {
            color: var(--star-yellow);
            font-size: 15px;
            font-weight: 600;
        }
        
        /* Enhanced Time Slots */
        .time-slots {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(100px, 1fr));
            gap: 12px;
            margin-top: 20px;
        }
        
        .time-slot {
            padding: 10px;
            border: 2px solid var(--border-color);
            border-radius: 8px;
            text-align: center;
            cursor: pointer;
            font-weight: 600;
            transition: all 0.2s;
        }
        
        .time-slot.available {
            background-color: #e8f8f0;
            border-color: var(--primary-green);
            color: var(--text-dark);
        }
        
        .time-slot.available:hover {
            background-color: #d5f0e1;
        }
        
        .time-slot.available.selected {
            background-color: var(--primary-green);
            color: white;
        }
        
        .time-slot.booked {
            background-color: #f9ebea;
            border-color: var(--primary-red);
            color: #999;
            cursor: not-allowed;
        }
        
        /* Enhanced Consultation Page */
        .consultation-header {
            display: flex;
            align-items: center;
            margin-bottom: 25px;
            padding-bottom: 18px;
            border-bottom: 1px solid var(--border-color);
        }
        
        .chat-area {
            height: 350px;
            border: 1px solid var(--border-color);
            border-radius: 10px;
            padding: 15px;
            margin-bottom: 20px;
            overflow-y: auto;
            background-color: #fafafa;
        }
        
        .message {
            margin-bottom: 12px;
            padding: 10px 14px;
            border-radius: 8px;
            max-width: 85%;
            position: relative;
            animation: messageIn 0.3s ease-out;
        }
        
        @keyframes messageIn {
            from { opacity: 0; transform: translateY(5px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .farmer-message {
            background-color: #e3f7ec;
            margin-left: auto;
            border-bottom-right-radius: 2px;
        }
        
        .doctor-message {
            background-color: #f0f0f0;
            margin-right: auto;
            border-bottom-left-radius: 2px;
        }
        
        .message-time {
            font-size: 11px;
            color: var(--text-light);
            text-align: right;
            margin-top: 4px;
        }
        
        .chat-input-area {
            display: flex;
            gap: 12px;
            margin-bottom: 18px;
        }
        
        #chat-input {
            flex: 1;
            padding: 12px;
            border: 1px solid var(--border-color);
            border-radius: 8px;
            resize: none;
            min-height: 60px;
        }
        
        #send-message {
            background-color: var(--primary-green);
            color: white;
            border: none;
            padding: 0 20px;
            border-radius: 8px;
            cursor: pointer;
            align-self: flex-end;
            height: 60px;
            width: 80px;
        }
        
        .file-upload {
            display: flex;
            align-items: center;
            margin-bottom: 18px;
            gap: 10px;
        }
        
        .file-upload-btn {
            background-color: white;
            color: var(--primary-blue);
            border: 2px solid var(--primary-blue);
            padding: 8px 15px;
            border-radius: 6px;
            cursor: pointer;
            font-size: 14px;
            font-weight: 600;
            transition: all 0.2s;
        }
        
        .file-upload-btn:hover {
            background-color: #f0f7fd;
        }
        
        #file-name {
            font-size: 14px;
            color: var(--text-light);
            flex: 1;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }
        
        .payment-section {
            margin-top: 25px;
            padding: 20px;
            background-color: #f8f9fa;
            border-radius: 10px;
            border: 1px solid var(--border-color);
            animation: fadeIn 0.5s ease-out;
        }
        
        .payment-methods {
            margin: 20px 0;
        }
        
        .payment-method {
            display: flex;
            align-items: center;
            margin-bottom: 15px;
            padding: 12px;
            border-radius: 8px;
            transition: all 0.2s;
        }
        
        .payment-method:hover {
            background-color: #f0f0f0;
        }
        
        .payment-method input {
            width: auto;
            margin-right: 12px;
        }
        
        .countdown {
            text-align: center;
            margin: 20px 0;
            font-size: 16px;
            color: var(--primary-red);
            font-weight: 600;
        }
        
        .call-notification {
            background-color: #e8f8f0;
            padding: 15px;
            border-radius: 8px;
            text-align: center;
            margin-bottom: 20px;
            display: none;
            border: 1px solid var(--primary-green);
            animation: pulse 2s infinite;
        }
        
        @keyframes pulse {
            0% { box-shadow: 0 0 0 0 rgba(39, 174, 96, 0.2); }
            70% { box-shadow: 0 0 0 10px rgba(39, 174, 96, 0); }
            100% { box-shadow: 0 0 0 0 rgba(39, 174, 96, 0); }
        }
        
        .call-button {
            background-color: var(--primary-green);
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 6px;
            cursor: pointer;
            font-size: 15px;
            font-weight: 600;
            margin-top: 10px;
            display: inline-block;
        }
        
        .doctor-contact {
            margin-top: 8px;
            font-size: 15px;
        }
        
        .doctor-contact strong {
            color: var(--text-dark);
        }

        /* Payment Success Modal */
        .modal-overlay {
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background-color: rgba(0,0,0,0.5);
            display: flex;
            justify-content: center;
            align-items: center;
            z-index: 1000;
            display: none;
        }
        
        .payment-success-modal {
            background-color: white;
            padding: 30px;
            border-radius: 12px;
            text-align: center;
            max-width: 350px;
            width: 90%;
            box-shadow: 0 5px 20px rgba(0,0,0,0.2);
            animation: fadeIn 0.3s ease-out;
        }
        
        .payment-success-icon {
            font-size: 60px;
            color: var(--primary-green);
            margin-bottom: 20px;
        }
        
        .payment-success-modal h3 {
            margin-bottom: 15px;
            color: var(--text-dark);
        }
        
        .payment-success-modal p {
            margin-bottom: 25px;
            color: var(--text-medium);
        }
        
        .modal-close-btn {
            background-color: var(--primary-green);
            color: white;
            border: none;
            padding: 12px 25px;
            border-radius: 8px;
            cursor: pointer;
            font-size: 16px;
            font-weight: 600;
            transition: all 0.3s;
        }
        
        .modal-close-btn:hover {
            background-color: var(--dark-green);
        }

        /* QR Code Section */
        .qr-code-section {
            text-align: center;
            margin: 25px 0;
        }

        .qr-code-container {
            background-color: white;
            padding: 15px;
            border-radius: 10px;
            display: inline-block;
            margin: 15px auto;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }

        #qr-code {
            width: 200px;
            height: 200px;
            margin: 0 auto;
            padding: 10px;
            border: 1px solid var(--border-color);
            border-radius: 8px;
            background-color: white;
        }

        .qr-instructions {
            margin-top: 15px;
            font-size: 14px;
            color: var(--text-medium);
        }

        .upi-apps {
            display: flex;
            justify-content: center;
            gap: 15px;
            margin-top: 15px;
        }

        .upi-apps img {
            height: 30px;
        }
        
        /* Responsive Adjustments */
        @media (max-width: 480px) {
            .page {
                padding: 20px 15px;
                margin: 15px auto;
                border-radius: 8px;
            }
            
            .logo {
                width: 80px;
                height: 80px;
                margin-bottom: 20px;
            }
            
            h1 {
                font-size: 22px;
                margin-bottom: 20px;
            }
            
            .doctor-card {
                padding: 15px;
            }
            
            .doctor-avatar {
                width: 60px;
                height: 60px;
                margin-right: 15px;
                font-size: 24px;
            }
            
            .time-slots {
                grid-template-columns: repeat(2, 1fr);
            }
            
            .chat-area {
                height: 300px;
            }

            #qr-code {
                width: 150px;
                height: 150px;
            }
        }
        
        /* Loading Spinner */
        .spinner {
            display: inline-block;
            width: 20px;
            height: 20px;
            border: 3px solid rgba(255,255,255,0.3);
            border-radius: 50%;
            border-top-color: white;
            animation: spin 1s ease-in-out infinite;
        }
        
        @keyframes spin {
            to { transform: rotate(360deg); }
        }
    </style>
</head>
<body>
    <!-- Doctor Booking Page (now the first page) -->
    <div id="booking-page" class="page active">
        <img src="https://static.vecteezy.com/system/resources/previews/000/620/338/original/cow-head-symbols-and-logo-vector-template.jpg" alt="CattleCare Logo" class="logo">
        <h1>Book Veterinary Appointment</h1>
        
        <div id="doctors-list">
            <div class="doctor-card" data-doctor="dr-kumar">
                <div class="doctor-avatar">DK</div>
                <div class="doctor-info">
                    <div class="doctor-name">Dr. Kumar</div>
                    <div class="doctor-specialty">General Cattle Specialist</div>
                    <div class="doctor-rating">★★★★☆ 4.2 (120 consults)</div>
                </div>
            </div>
            
            <div class="doctor-card" data-doctor="dr-priya">
                <div class="doctor-avatar">DP</div>
                <div class="doctor-info">
                    <div class="doctor-name">Dr. Priya</div>
                    <div class="doctor-specialty">Reproductive Health Expert</div>
                    <div class="doctor-rating">★★★★★ 4.8 (95 consults)</div>
                </div>
            </div>
            
            <div class="doctor-card" data-doctor="dr-rajesh">
                <div class="doctor-avatar">DR</div>
                <div class="doctor-info">
                    <div class="doctor-name">Dr. Rajesh</div>
                    <div class="doctor-specialty">Surgical Specialist</div>
                    <div class="doctor-rating">★★★★☆ 4.5 (80 consults)</div>
                </div>
            </div>
        </div>
        
        <div id="time-selection" style="display: none;">
            <h2>Select Available Time Slot</h2>
            <p style="color: var(--text-light); margin-bottom: 15px;">Available slots for <span id="selected-doctor-name" style="font-weight: 600;"></span></p>
            
            <div class="time-slots">
                <div class="time-slot available">9:00 AM</div>
                <div class="time-slot available">10:00 AM</div>
                <div class="time-slot booked">11:00 AM</div>
                <div class="time-slot available">2:00 PM</div>
                <div class="time-slot available">3:00 PM</div>
                <div class="time-slot booked">4:00 PM</div>
            </div>
            
            <button id="confirm-booking" class="primary-btn" style="margin-top: 25px;">
                <i class="fas fa-calendar-check"></i>
                <span id="confirm-btn-text">Confirm Appointment</span>
                <span id="confirm-spinner" class="spinner" style="display: none;"></span>
            </button>
            <button id="back-to-doctors" class="secondary-btn" style="margin-top: 10px; width: 100%;">
                <i class="fas fa-arrow-left"></i> Back to Doctors
            </button>
        </div>
    </div>
    
    <!-- Consultation Page -->
    <div id="consultation-page" class="page">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 25px;">
            <h1>Consultation</h1>
            <button id="back-to-booking" class="secondary-btn">
                <i class="fas fa-arrow-left"></i> Back
            </button>
        </div>

        <div class="consultation-header">
            <div class="doctor-avatar" id="consult-doctor-avatar">DK</div>
            <div class="doctor-info">
                <div class="doctor-name" id="consult-doctor-name">Dr. Kumar</div>
                <div class="doctor-specialty">General Cattle Specialist</div>
                <div class="doctor-contact">
                    Phone: <strong id="doctor-phone">+91 98765 43210</strong>
                    <button class="call-button" id="call-now">
                        <i class="fas fa-phone"></i> Call Now
                    </button>
                </div>
            </div>
        </div>
        
        <div class="call-notification" id="call-notification">
            <div style="margin-bottom: 8px;">
                <strong>Doctor will call you shortly!</strong>
            </div>
            <div style="margin-bottom: 8px;">
                Time remaining: <span id="countdown">5:00</span> minutes
            </div>
            <div>
                Your number: <strong id="user-phone">+91 9876543210</strong>
            </div>
        </div>
        
        <div class="chat-area" id="chat-area">
            <div class="message doctor-message">
                Hello! I'm Dr. Kumar. How can I help you with your cattle today?
                <div class="message-time">Today at <span id="current-time">10:30 AM</span></div>
            </div>
        </div>
        
        <div class="file-upload">
            <input type="file" id="image-upload" accept="image/*" style="display: none;">
            <button class="file-upload-btn" id="upload-btn">
                <i class="fas fa-camera"></i> Upload Photo
            </button>
            <span id="file-name">No file selected</span>
        </div>
        
        <div class="chat-input-area">
            <textarea id="chat-input" placeholder="Describe your cattle's issue..."></textarea>
            <button id="send-message" class="primary-btn" style="width: auto; height: 60px;">
                <i class="fas fa-paper-plane"></i> Send
            </button>
        </div>
    </div>

    <!-- Payment Page -->
    <div id="payment-page" class="page">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 25px;">
            <h1>Complete Payment</h1>
            <button id="back-to-consultation" class="secondary-btn">
                <i class="fas fa-arrow-left"></i> Back
            </button>
        </div>
        
        <div class="payment-section">
            <h2>Consultation Summary</h2>
            <div style="background-color: #f8f9fa; padding: 15px; border-radius: 8px; margin-bottom: 20px;">
                <div style="display: flex; justify-content: space-between; margin-bottom: 10px;">
                    <span>Doctor:</span>
                    <strong id="payment-doctor-name">Dr. Kumar</strong>
                </div>
                <div style="display: flex; justify-content: space-between; margin-bottom: 10px;">
                    <span>Duration:</span>
                    <strong>15 minutes</strong>
                </div>
                <div style="display: flex; justify-content: space-between;">
                    <span>Date & Time:</span>
                    <strong id="payment-time-slot">Today at 2:00 PM</strong>
                </div>
            </div>
            
            <div style="text-align: center; margin: 25px 0;">
                <div style="font-size: 14px; color: var(--text-light);">Total Amount</div>
                <div style="font-size: 32px; font-weight: bold; color: var(--primary-green);">₹500</div>
            </div>
            
            <h3 style="margin-bottom: 15px;">Select Payment Method</h3>
            <div class="payment-methods">
                <div class="payment-method">
                    <input type="radio" name="payment" id="payment-upi" checked>
                    <label for="payment-upi">UPI Payment (Google Pay, PhonePe, etc.)</label>
                </div>
                <div class="payment-method">
                    <input type="radio" name="payment" id="payment-card">
                    <label for="payment-card">Credit/Debit Card</label>
                </div>
            </div>

            <!-- QR Code Section -->
            <div class="qr-code-section" id="qr-code-section">
                <h3>Scan to Pay</h3>
                <div class="qr-code-container">
                    <div id="qr-code"></div>
                </div>
                <div class="qr-instructions">
                    Scan this QR code with any UPI app to complete your payment
                </div>
                <div class="upi-apps">
                    <img src="https://upload.wikimedia.org/wikipedia/commons/0/0b/Google_Pay_%28GPay%29_Logo.svg" alt="Google Pay">
                    <img src="https://upload.wikimedia.org/wikipedia/commons/5/57/PhonePe_Logo.svg" alt="PhonePe">
                    <img src="https://upload.wikimedia.org/wikipedia/commons/1/17/Paytm_Logo_2015.svg" alt="Paytm">
                </div>
            </div>
            
            <button id="complete-payment" class="primary-btn" style="margin-top: 30px;">
                <i class="fas fa-rupee-sign"></i>
                <span id="payment-btn-text">Pay ₹500</span>
                <span id="payment-spinner" class="spinner" style="display: none;"></span>
            </button>
        </div>
    </div>

    <!-- Payment Success Modal -->
    <div class="modal-overlay" id="payment-success-modal">
        <div class="payment-success-modal">
            <div class="payment-success-icon">
                <i class="fas fa-check-circle"></i>
            </div>
            <h3>Payment Successful!</h3>
            <p>Your payment of ₹500 has been completed successfully. A receipt has been sent to your registered number.</p>
            <button class="modal-close-btn" id="close-payment-modal">
                <i class="fas fa-check"></i> Done
            </button>
        </div>
    </div>

    <!-- Font Awesome for icons -->
    <script src="https://kit.fontawesome.com/a076d05399.js" crossorigin="anonymous"></script>
    <!-- QR Code Library -->
    <script src="https://cdn.rawgit.com/davidshimjs/qrcodejs/gh-pages/qrcode.min.js"></script>

    <script>
        // Set current time
        function updateCurrentTime() {
            const now = new Date();
            const timeString = now.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
            document.getElementById('current-time').textContent = timeString;
        }
        setInterval(updateCurrentTime, 60000);
        updateCurrentTime();
        
        // Navigation functions
        function switchPage(from, to) {
            document.getElementById(from).classList.remove('active');
            document.getElementById(to).classList.add('active');
        }
        
        // Back button functionality
        document.getElementById('back-to-doctors').addEventListener('click', function() {
            document.getElementById('doctors-list').style.display = 'block';
            document.getElementById('time-selection').style.display = 'none';
            document.querySelectorAll('.time-slot').forEach(s => s.classList.remove('selected'));
        });
        
        document.getElementById('back-to-booking').addEventListener('click', function() {
            switchPage('consultation-page', 'booking-page');
        });
        
        document.getElementById('back-to-consultation').addEventListener('click', function() {
            switchPage('payment-page', 'consultation-page');
        });
        
        // Doctor Selection
        document.querySelectorAll('.doctor-card').forEach(card => {
            card.addEventListener('click', function() {
                document.getElementById('doctors-list').style.display = 'none';
                document.getElementById('time-selection').style.display = 'block';
                
                // Set doctor info for consultation page
                const doctorName = this.querySelector('.doctor-name').textContent;
                const doctorInitials = doctorName.split(' ').map(n => n[0]).join('');
                
                document.getElementById('consult-doctor-name').textContent = doctorName;
                document.getElementById('consult-doctor-avatar').textContent = doctorInitials;
                document.getElementById('selected-doctor-name').textContent = doctorName;
                document.getElementById('payment-doctor-name').textContent = doctorName;
                
                // Set different phone numbers for doctors (simulated)
                const doctorId = this.dataset.doctor;
                const doctorPhones = {
                    'dr-kumar': '+91 98765 43210',
                    'dr-priya': '+91 87654 32109',
                    'dr-rajesh': '+91 76543 21098'
                };
                document.getElementById('doctor-phone').textContent = doctorPhones[doctorId];
            });
        });
        
        // Time Slot Selection
        document.querySelectorAll('.time-slot.available').forEach(slot => {
            slot.addEventListener('click', function() {
                document.querySelectorAll('.time-slot').forEach(s => s.classList.remove('selected'));
                this.classList.add('selected');
            });
        });
        
        // Confirm Booking
        document.getElementById('confirm-booking').addEventListener('click', function() {
            const selectedSlot = document.querySelector('.time-slot.selected');
            if (selectedSlot) {
                showLoading('confirm');
                
                // Simulate booking confirmation delay
                setTimeout(() => {
                    hideLoading('confirm');
                    switchPage('booking-page', 'consultation-page');
                    
                    // Set the selected time slot
                    document.getElementById('payment-time-slot').textContent = `Today at ${selectedSlot.textContent}`;
                    
                    // Show booking confirmation in chat
                    addMessage(`Your appointment is confirmed for ${selectedSlot.textContent} with ${document.getElementById('consult-doctor-name').textContent}`, 'doctor');
                }, 1000);
            } else {
                alert('Please select a time slot');
            }
        });
        
        // Chat Functionality
        document.getElementById('send-message').addEventListener('click', sendMessage);
        document.getElementById('chat-input').addEventListener('keypress', function(e) {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                sendMessage();
            }
        });
        
        function sendMessage() {
            const message = document.getElementById('chat-input').value.trim();
            if (message) {
                addMessage(message, 'farmer');
                document.getElementById('chat-input').value = '';
                
                // Simulate doctor reply after 1-3 seconds
                setTimeout(() => {
                    const replies = [
                        "I understand your concern. Let me check...",
                        "This is a common issue. I recommend...",
                        "Can you share more details about when this started?",
                        "Based on what you've described, I suggest...",
                        "Would you like me to arrange a farm visit?"
                    ];
                    const randomReply = replies[Math.floor(Math.random() * replies.length)];
                    addMessage(randomReply, 'doctor');
                    
                    // Show payment page after some messages
                    if (Math.random() > 0.5) {
                        setTimeout(() => {
                            showPaymentPage();
                        }, 500);
                    }
                }, 1000 + Math.random() * 2000);
            }
        }
        
        function addMessage(text, sender) {
            const chatArea = document.getElementById('chat-area');
            const messageDiv = document.createElement('div');
            messageDiv.className = `message ${sender}-message`;
            messageDiv.innerHTML = `
                ${text}
                <div class="message-time">Today at ${getCurrentTime()}</div>
            `;
            chatArea.appendChild(messageDiv);
            chatArea.scrollTop = chatArea.scrollHeight;
        }
        
        function getCurrentTime() {
            const now = new Date();
            return now.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
        }
        
        // File Upload
        document.getElementById('upload-btn').addEventListener('click', function() {
            document.getElementById('image-upload').click();
        });
        
        document.getElementById('image-upload').addEventListener('change', function(e) {
            const fileName = e.target.files[0]?.name || 'No file selected';
            document.getElementById('file-name').textContent = fileName;
            
            // Simulate sending the image
            if (e.target.files.length > 0) {
                setTimeout(() => {
                    addMessage('[Photo uploaded]', 'farmer');
                    
                    // Doctor replies to photo
                    setTimeout(() => {
                        addMessage('Thank you for the photo. I can see the issue...', 'doctor');
                    }, 1500);
                }, 500);
            }
        });
        
        // Call Now button
        document.getElementById('call-now').addEventListener('click', function() {
            alert(`Calling ${document.getElementById('doctor-phone').textContent}...`);
            setTimeout(() => {
                showPaymentPage();
            }, 3000);
        });
        
        // Payment Page Functionality
        function showPaymentPage() {
            switchPage('consultation-page', 'payment-page');
            generateQRCode();
        }
        
        // Generate UPI QR Code
        function generateQRCode() {
            // Clear previous QR code if any
            document.getElementById('qr-code').innerHTML = '';
            
            // Create UPI payment link
            const upiId = 'cattlecare@upi';
            const amount = '500';
            const name = 'CattleCare';
            const note = 'Veterinary Consultation';
            
            const upiLink = `upi://pay?pa=${upiId}&pn=${encodeURIComponent(name)}&am=${amount}&tn=${encodeURIComponent(note)}`;
            
            // Generate QR code
            new QRCode(document.getElementById('qr-code'), {
                text: upiLink,
                width: 200,
                height: 200,
                colorDark: "#000000",
                colorLight: "#ffffff",
                correctLevel: QRCode.CorrectLevel.H
            });
        }
        
        // Complete Payment
        document.getElementById('complete-payment').addEventListener('click', function() {
            showLoading('payment');
            
            // Simulate payment processing
            setTimeout(() => {
                hideLoading('payment');
                
                // Show payment success modal
                document.getElementById('payment-success-modal').style.display = 'flex';
                
                // Add thank you message to chat
                addMessage('Payment successful! Your receipt has been sent to your registered number.', 'doctor');
            }, 2000);
        });
        
        // Close Payment Modal
        document.getElementById('close-payment-modal').addEventListener('click', function() {
            document.getElementById('payment-success-modal').style.display = 'none';
            switchPage('payment-page', 'booking-page');
            // Reset to doctor selection
            document.getElementById('doctors-list').style.display = 'block';
            document.getElementById('time-selection').style.display = 'none';
            document.querySelectorAll('.time-slot').forEach(s => s.classList.remove('selected'));
        });
        
        // Loading indicators
        function showLoading(type) {
            document.getElementById(`${type}-btn-text`).style.display = 'none';
            document.getElementById(`${type}-spinner`).style.display = 'inline-block';
            document.getElementById(`${type === 'confirm' ? 'confirm-booking' : 'complete-payment'}`).disabled = true;
        }
        
        function hideLoading(type) {
            document.getElementById(`${type}-btn-text`).style.display = 'inline';
            document.getElementById(`${type}-spinner`).style.display = 'none';
            document.getElementById(`${type === 'confirm' ? 'confirm-booking' : 'complete-payment'}`).disabled = false;
        }
    </script>
</body>
</html>
"""

def main():
    st.set_page_config(
        page_title="CattleCare - Veterinary Solution",
        page_icon="🐄",
        layout="wide"
    )
    
    # Hide Streamlit default elements
    hide_streamlit_style = """
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
    """
    st.markdown(hide_streamlit_style, unsafe_allow_html=True)
    
    # Render the CattleCare application
    html(CATTLE_CARE_HTML, height=1000, scrolling=True)

if __name__ == "__main__":
    main()