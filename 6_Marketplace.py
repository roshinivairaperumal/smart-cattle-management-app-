import streamlit as st
from streamlit.components.v1 import html
import base64

# Complete HTML/CSS/JS for the marketplace
MARKETPLACE_HTML = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>DairyMarket Hub</title>
    <style>
        :root {{
            --primary-color: #3498db;
            --secondary-color: #2980b9;
            --accent-color: #f39c12;
            --light-color: #ecf0f1;
            --dark-color: #2c3e50;
            --success-color: #27ae60;
            --text-color: #333;
            --white: #fff;
        }}

        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }}

        body {{
            color: var(--text-color);
            line-height: 1.6;
            background-color: var(--light-color);
        }}

        a {{
            text-decoration: none;
            color: var(--primary-color);
        }}

        /* Header Styles */
        header {{
            background-color: var(--white);
            box-shadow: 0 2px 5px rgba(0, 0, 0, 0.1);
            padding: 1rem 0;
            position: sticky;
            top: 0;
            z-index: 100;
        }}

        .container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 0 1rem;
        }}

        .header-content {{
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}

        .logo {{
            font-size: 1.8rem;
            font-weight: bold;
            color: var(--dark-color);
        }}

        .logo span {{
            color: var(--primary-color);
        }}

        nav ul {{
            display: flex;
            list-style: none;
        }}

        nav ul li {{
            margin-left: 1.5rem;
        }}

        nav ul li a {{
            color: var(--dark-color);
            font-weight: 500;
            transition: color 0.3s;
        }}

        nav ul li a:hover {{
            color: var(--primary-color);
        }}

        /* Hero Section */
        .hero {{
            background: linear-gradient(rgba(0, 0, 0, 0.6), rgba(0, 0, 0, 0.6)), url('https://images.unsplash.com/photo-1500595046743-cd271d694d30?ixlib=rb-1.2.1&auto=format&fit=crop&w=1350&q=80');
            background-size: cover;
            background-position: center;
            color: var(--white);
            text-align: center;
            padding: 4rem 1rem;
            margin-bottom: 2rem;
        }}

        .hero h1 {{
            font-size: 2.5rem;
            margin-bottom: 1rem;
        }}

        .hero p {{
            font-size: 1.2rem;
            max-width: 800px;
            margin: 0 auto 2rem;
        }}

        .btn {{
            display: inline-block;
            background-color: var(--accent-color);
            color: var(--white);
            padding: 0.8rem 1.8rem;
            border-radius: 5px;
            font-weight: bold;
            transition: background-color 0.3s;
            border: none;
            cursor: pointer;
            font-size: 1rem;
        }}

        .btn:hover {{
            background-color: #e67e22;
        }}

        .btn-outline {{
            background-color: transparent;
            border: 2px solid var(--white);
            margin-left: 1rem;
        }}

        .btn-outline:hover {{
            background-color: rgba(255, 255, 255, 0.1);
        }}

        /* Products Section */
        .section-title {{
            text-align: center;
            margin: 2rem 0;
            color: var(--dark-color);
        }}

        .products-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
            gap: 1.5rem;
            margin: 2rem 0;
        }}

        .product-card {{
            background-color: var(--white);
            border-radius: 8px;
            overflow: hidden;
            box-shadow: 0 3px 10px rgba(0, 0, 0, 0.1);
            transition: transform 0.3s, box-shadow 0.3s;
        }}

        .product-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2);
        }}

        .product-image {{
            height: 200px;
            overflow: hidden;
        }}

        .product-image img {{
            width: 100%;
            height: 100%;
            object-fit: cover;
            transition: transform 0.5s;
        }}

        .product-card:hover .product-image img {{
            transform: scale(1.05);
        }}

        .product-info {{
            padding: 1.2rem;
        }}

        .product-title {{
            font-size: 1.2rem;
            margin-bottom: 0.5rem;
            color: var(--dark-color);
        }}

        .product-price {{
            font-weight: bold;
            color: var(--primary-color);
            font-size: 1.1rem;
            margin-bottom: 0.8rem;
        }}

        .product-description {{
            color: #666;
            margin-bottom: 1rem;
            font-size: 0.9rem;
        }}

        .product-actions {{
            display: flex;
            justify-content: space-between;
        }}

        .whatsapp-btn {{
            background-color: #25D366;
        }}

        .whatsapp-btn:hover {{
            background-color: #128C7E;
        }}

        /* How It Works Section */
        .how-it-works {{
            background-color: var(--white);
            padding: 3rem 0;
            margin: 3rem 0;
        }}

        .steps {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 2rem;
            margin-top: 2rem;
        }}

        .step {{
            text-align: center;
            padding: 1.5rem;
        }}

        .step-icon {{
            font-size: 2.5rem;
            color: var(--primary-color);
            margin-bottom: 1rem;
        }}

        /* Footer */
        footer {{
            background-color: var(--dark-color);
            color: var(--white);
            padding: 3rem 0 1rem;
        }}

        .footer-content {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 2rem;
            margin-bottom: 2rem;
        }}

        .social-links a {{
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 40px;
            height: 40px;
            background-color: rgba(255, 255, 255, 0.1);
            border-radius: 50%;
            margin-right: 1rem;
            color: var(--white);
            transition: background-color 0.3s;
        }}

        /* Modal Styles */
        .modal {{
            display: none;
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background-color: rgba(0,0,0,0.7);
            z-index: 1000;
            overflow: auto;
        }}

        .modal-content {{
            background-color: var(--white);
            margin: 5% auto;
            padding: 2rem;
            border-radius: 8px;
            width: 80%;
            max-width: 800px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.3);
        }}

        .close-btn {{
            color: #aaa;
            float: right;
            font-size: 28px;
            font-weight: bold;
            cursor: pointer;
        }}

        /* Form Styles */
        .form-group {{
            margin-bottom: 1.5rem;
        }}

        .form-group label {{
            display: block;
            margin-bottom: 0.5rem;
            font-weight: 500;
        }}

        .form-group input,
        .form-group select,
        .form-group textarea {{
            width: 100%;
            padding: 0.8rem;
            border: 1px solid #ddd;
            border-radius: 5px;
            font-size: 1rem;
        }}

        .form-row {{
            display: flex;
            gap: 1rem;
        }}

        /* Responsive Design */
        @media (max-width: 768px) {{
            .header-content {{
                flex-direction: column;
            }}
            nav ul {{
                margin-top: 1rem;
            }}
            .hero h1 {{
                font-size: 2rem;
            }}
            .form-row {{
                flex-direction: column;
            }}
        }}
    </style>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0-beta3/css/all.min.css">
</head>
<body>
    <!-- Main Page -->
    <div id="main-page">
        <header>
            <div class="container">
                <div class="header-content">
                    <div class="logo">DairyMarket <span>Hub</span></div>
                    <nav>
                        <ul>
                            <li><a href="#accessories">Accessories</a></li>
                            <li><a href="#byproducts">By-Products</a></li>
                            <li><a href="#dairy">Dairy Products</a></li>
                            <li><a href="#how-it-works">How It Works</a></li>
                        </ul>
                    </nav>
                </div>
            </div>
        </header>

        <section class="hero">
            <div class="container">
                <h1>Connect, Buy & Sell Dairy Farming Essentials</h1>
                <p>DairyMarket Hub is your one-stop platform for all dairy farming needs</p>
                <div>
                    <button class="btn" onclick="showSellForm()">Sell Products</button>
                    <button class="btn btn-outline" onclick="scrollToProducts()">Browse Marketplace</button>
                </div>
            </div>
        </section>

        <section id="accessories">
            <div class="container">
                <h2 class="section-title">Cow Accessories</h2>
                <div class="products-grid">
                    <div class="product-card">
                        <div class="product-image">
                            <img src="https://m.media-amazon.com/images/I/71h4V8hXQTL.AC_UF1000,1000_QL80.jpg" alt="Milk Pail">
                        </div>
                        <div class="product-info">
                            <h3 class="product-title">Stainless Steel Milk Pail</h3>
                            <div class="product-price">₹1,200</div>
                            <p class="product-description">10-liter capacity with easy-pour spout. Rust-proof and durable.</p>
                            <div class="product-actions">
                                <button class="btn" onclick="showBuyForm('Stainless Steel Milk Pail', '₹1,200')">Buy Now</button>
                                <button class="btn whatsapp-btn" onclick="contactWhatsApp('Stainless Steel Milk Pail', '₹1,200')">
                                    <i class="fab fa-whatsapp"></i> Contact
                                </button>
                            </div>
                        </div>
                    </div>
                    
                    <div class="product-card">
                        <div class="product-image">
                            <img src="https://m.media-amazon.com/images/I/61X5QkK5WVL._AC_UF1000,1000_QL80_.jpg" alt="Cow Halter">
                        </div>
                        <div class="product-info">
                            <h3 class="product-title">Premium Nylon Cow Halter</h3>
                            <div class="product-price">₹450</div>
                            <p class="product-description">Durable nylon halter with adjustable straps for comfortable fit.</p>
                            <div class="product-actions">
                                <button class="btn" onclick="showBuyForm('Premium Nylon Cow Halter', '₹450')">Buy Now</button>
                                <button class="btn whatsapp-btn" onclick="contactWhatsApp('Premium Nylon Cow Halter', '₹450')">
                                    <i class="fab fa-whatsapp"></i> Contact
                                </button>
                            </div>
                        </div>
                    </div>
                    
                    <div class="product-card">
                        <div class="product-image">
                            <img src="https://m.media-amazon.com/images/I/71YHBlW-1VL._AC_UF1000,1000_QL80_.jpg" alt="Grooming Kit">
                        </div>
                        <div class="product-info">
                            <h3 class="product-title">Complete Cow Grooming Kit</h3>
                            <div class="product-price">₹1,850</div>
                            <p class="product-description">Includes brushes, combs, and hoof care tools. 12-piece set.</p>
                            <div class="product-actions">
                                <button class="btn" onclick="showBuyForm('Complete Cow Grooming Kit', '₹1,850')">Buy Now</button>
                                <button class="btn whatsapp-btn" onclick="contactWhatsApp('Complete Cow Grooming Kit', '₹1,850')">
                                    <i class="fab fa-whatsapp"></i> Contact
                                </button>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <section id="byproducts">
            <div class="container">
                <h2 class="section-title">Dairy By-Products</h2>
                <div class="products-grid">
                    <div class="product-card">
                        <div class="product-image">
                            <img src="https://www.jiomart.com/images/product/original/490000283/patanjali-cow-dung-cake-12-pieces-product-images-o490000283-p490000283-0-202203171258.jpg" alt="Cow Dung Cakes">
                        </div>
                        <div class="product-info">
                            <h3 class="product-title">Cow Dung Cakes (Pack of 25)</h3>
                            <div class="product-price">₹200</div>
                            <p class="product-description">Organic, sun-dried cow dung cakes for puja and farming.</p>
                            <div class="product-actions">
                                <button class="btn" onclick="showBuyForm('Cow Dung Cakes (Pack of 25)', '₹200')">Buy Now</button>
                                <button class="btn whatsapp-btn" onclick="contactWhatsApp('Cow Dung Cakes (Pack of 25)', '₹200')">
                                    <i class="fab fa-whatsapp"></i> Contact
                                </button>
                            </div>
                        </div>
                    </div>
                    
                    <div class="product-card">
                        <div class="product-image">
                            <img src="https://5.imimg.com/data5/SELLER/Default/2022/1/DF/VA/GT/3026320/vermicompost-500x500.jpg" alt="Vermicompost">
                        </div>
                        <div class="product-info">
                            <h3 class="product-title">Vermicompost (50kg bag)</h3>
                            <div class="product-price">₹600</div>
                            <p class="product-description">High-quality organic fertilizer from cow dung.</p>
                            <div class="product-actions">
                                <button class="btn" onclick="showBuyForm('Vermicompost (50kg bag)', '₹600')">Buy Now</button>
                                <button class="btn whatsapp-btn" onclick="contactWhatsApp('Vermicompost (50kg bag)', '₹600')">
                                    <i class="fab fa-whatsapp"></i> Contact
                                </button>
                            </div>
                        </div>
                    </div>
                    
                    <div class="product-card">
                        <div class="product-image">
                            <img src="https://www.bigbasket.com/media/uploads/p/l/10000148_24-fresho-cow-ghee.jpg" alt="Cow Ghee">
                        </div>
                        <div class="product-info">
                            <h3 class="product-title">Organic Cow Ghee</h3>
                            <div class="product-price">₹550/kg</div>
                            <p class="product-description">Pure desi ghee made from A2 milk. 100% natural.</p>
                            <div class="product-actions">
                                <button class="btn" onclick="showBuyForm('Organic Cow Ghee', '₹550/kg')">Buy Now</button>
                                <button class="btn whatsapp-btn" onclick="contactWhatsApp('Organic Cow Ghee', '₹550/kg')">
                                    <i class="fab fa-whatsapp"></i> Contact
                                </button>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <section id="dairy">
            <div class="container">
                <h2 class="section-title">Dairy Products</h2>
                <div class="products-grid">
                    <div class="product-card">
                        <div class="product-image">
                            <img src="https://www.bigbasket.com/media/uploads/p/l/40011069_6-amul-taar-standardized-toned-milk.jpg" alt="Cow Milk">
                        </div>
                        <div class="product-info">
                            <h3 class="product-title">Fresh Cow Milk (Liter)</h3>
                            <div class="product-price">₹50</div>
                            <p class="product-description">Pure, unadulterated cow milk. Daily delivery available.</p>
                            <div class="product-actions">
                                <button class="btn" onclick="showBuyForm('Fresh Cow Milk (Liter)', '₹50')">Buy Now</button>
                                <button class="btn whatsapp-btn" onclick="contactWhatsApp('Fresh Cow Milk (Liter)', '₹50')">
                                    <i class="fab fa-whatsapp"></i> Contact
                                </button>
                            </div>
                        </div>
                    </div>
                    
                    <div class="product-card">
                        <div class="product-image">
                            <img src="https://www.bigbasket.com/media/uploads/p/l/10000159_25-fresho-paneer.jpg" alt="Fresh Paneer">
                        </div>
                        <div class="product-info">
                            <h3 class="product-title">Fresh Cow Milk Paneer</h3>
                            <div class="product-price">₹300/kg</div>
                            <p class="product-description">Homemade paneer from pure cow milk. Daily fresh.</p>
                            <div class="product-actions">
                                <button class="btn" onclick="showBuyForm('Fresh Cow Milk Paneer', '₹300/kg')">Buy Now</button>
                                <button class="btn whatsapp-btn" onclick="contactWhatsApp('Fresh Cow Milk Paneer', '₹300/kg')">
                                    <i class="fab fa-whatsapp"></i> Contact
                                </button>
                            </div>
                        </div>
                    </div>
                    
                    <div class="product-card">
                        <div class="product-image">
                            <img src="https://www.bigbasket.com/media/uploads/p/l/10000204_19-fresho-curd.jpg" alt="Fresh Curd">
                        </div>
                        <div class="product-info">
                            <h3 class="product-title">Fresh Cow Milk Curd</h3>
                            <div class="product-price">₹60/500g</div>
                            <p class="product-description">Thick and creamy curd made from pure cow milk.</p>
                            <div class="product-actions">
                                <button class="btn" onclick="showBuyForm('Fresh Cow Milk Curd', '₹60/500g')">Buy Now</button>
                                <button class="btn whatsapp-btn" onclick="contactWhatsApp('Fresh Cow Milk Curd', '₹60/500g')">
                                    <i class="fab fa-whatsapp"></i> Contact
                                </button>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <section class="how-it-works" id="how-it-works">
            <div class="container">
                <h2 class="section-title">How It Works</h2>
                <div class="steps">
                    <div class="step">
                        <div class="step-icon"><i class="fas fa-user-plus"></i></div>
                        <h3>Create Account</h3>
                        <p>Register as a buyer or seller in minutes</p>
                    </div>
                    <div class="step">
                        <div class="step-icon"><i class="fas fa-upload"></i></div>
                        <h3>List Products</h3>
                        <p>Sellers can upload products with photos</p>
                    </div>
                    <div class="step">
                        <div class="step-icon"><i class="fas fa-search"></i></div>
                        <h3>Browse & Search</h3>
                        <p>Buyers can find what they need</p>
                    </div>
                    <div class="step">
                        <div class="step-icon"><i class="fas fa-handshake"></i></div>
                        <h3>Connect & Trade</h3>
                        <p>Complete transactions securely</p>
                    </div>
                </div>
            </div>
        </section>

        <footer>
            <div class="container">
                <div class="footer-content">
                    <div class="footer-column">
                        <h3>DairyMarket Hub</h3>
                        <p>Empowering dairy farmers with a dedicated marketplace</p>
                        <div class="social-links">
                            <a href="#"><i class="fab fa-facebook-f"></i></a>
                            <a href="#"><i class="fab fa-twitter"></i></a>
                            <a href="#"><i class="fab fa-instagram"></i></a>
                        </div>
                    </div>
                    <div class="footer-column">
                        <h3>Quick Links</h3>
                        <ul>
                            <li><a href="#" onclick="showMainPage()">Home</a></li>
                            <li><a href="#accessories">Accessories</a></li>
                            <li><a href="#byproducts">By-Products</a></li>
                        </ul>
                    </div>
                    <div class="footer-column">
                        <h3>Help & Support</h3>
                        <ul>
                            <li><a href="#">FAQs</a></li>
                            <li><a href="#">Contact Us</a></li>
                        </ul>
                    </div>
                </div>
                <div class="copyright">
                    <p>&copy; 2023 DairyMarket Hub. All rights reserved.</p>
                </div>
            </div>
        </footer>
    </div>

    <!-- Buy Modal -->
    <div id="buy-modal" class="modal">
        <div class="modal-content">
            <span class="close-btn" onclick="closeModal('buy-modal')">&times;</span>
            <h2 id="buy-product-title"></h2>
            <div class="buy-product-price" id="buy-product-price"></div>
            <form id="order-form" onsubmit="submitOrder(event)">
                <div class="form-row">
                    <div class="form-group">
                        <label for="name">Full Name</label>
                        <input type="text" id="name" required>
                    </div>
                    <div class="form-group">
                        <label for="phone">Phone Number</label>
                        <input type="tel" id="phone" required>
                    </div>
                </div>
                <div class="form-group">
                    <label for="address">Delivery Address</label>
                    <textarea id="address" rows="3" required></textarea>
                </div>
                <button type="submit" class="btn">Place Order</button>
            </form>
        </div>
    </div>

    <!-- WhatsApp Modal -->
    <div id="whatsapp-modal" class="modal">
        <div class="modal-content">
            <span class="close-btn" onclick="closeModal('whatsapp-modal')">&times;</span>
            <div style="text-align: center;">
                <i class="fab fa-whatsapp" style="font-size: 4rem; color: #25D366;"></i>
                <h2>Contact Seller</h2>
                <p>You're contacting about: <strong id="whatsapp-product-name"></strong></p>
                <p>Price: <strong id="whatsapp-product-price"></strong></p>
                <form id="whatsapp-form" onsubmit="sendWhatsAppMessage(event)">
                    <div class="form-group">
                        <label for="whatsapp-phone">Your WhatsApp Number</label>
                        <input type="tel" id="whatsapp-phone" required>
                    </div>
                    <div class="form-group">
                        <label for="whatsapp-message">Message</label>
                        <textarea id="whatsapp-message" rows="3" required></textarea>
                    </div>
                    <button type="submit" class="btn whatsapp-btn">
                        <i class="fab fa-whatsapp"></i> Send Message
                    </button>
                </form>
            </div>
        </div>
    </div>

    <!-- Sell Product Modal -->
    <div id="sell-modal" class="modal">
        <div class="modal-content">
            <span class="close-btn" onclick="closeModal('sell-modal')">&times;</span>
            <h2>Sell Your Product</h2>
            <form id="sell-form" onsubmit="submitProduct(event)">
                <div class="form-group">
                    <label for="product-name">Product Name</label>
                    <input type="text" id="product-name" required>
                </div>
                <div class="form-group">
                    <label for="product-price">Price</label>
                    <input type="text" id="product-price" required>
                </div>
                <div class="form-group">
                    <label for="product-category">Category</label>
                    <select id="product-category" required>
                        <option value="">Select category</option>
                        <option value="accessories">Accessories</option>
                        <option value="byproducts">By-Products</option>
                        <option value="dairy">Dairy Products</option>
                    </select>
                </div>
                <div class="form-group">
                    <label for="product-description">Description</label>
                    <textarea id="product-description" rows="3" required></textarea>
                </div>
                <div class="form-group">
                    <label for="product-image">Product Image</label>
                    <input type="file" id="product-image" accept="image/*">
                </div>
                <button type="submit" class="btn">List Product</button>
            </form>
        </div>
    </div>

    <script>
        // Modal functions
        function showModal(modalId) {{
            document.getElementById(modalId).style.display = 'block';
        }}

        function closeModal(modalId) {{
            document.getElementById(modalId).style.display = 'none';
        }}

        // Product functions
        function showBuyForm(title, price) {{
            document.getElementById('buy-product-title').textContent = title;
            document.getElementById('buy-product-price').textContent = price;
            showModal('buy-modal');
        }}

        function contactWhatsApp(title, price) {{
            document.getElementById('whatsapp-product-name').textContent = title;
            document.getElementById('whatsapp-product-price').textContent = price;
            showModal('whatsapp-modal');
        }}

        function showSellForm() {{
            showModal('sell-modal');
        }}

        function scrollToProducts() {{
            document.querySelector('#accessories').scrollIntoView({{
                behavior: 'smooth'
            }});
        }}

        // Form submissions
        function submitOrder(event) {{
            event.preventDefault();
            alert('Order submitted successfully! We will contact you shortly.');
            closeModal('buy-modal');
        }}

        function sendWhatsAppMessage(event) {{
            event.preventDefault();
            const product = document.getElementById('whatsapp-product-name').textContent;
            const phone = document.getElementById('whatsapp-phone').value;
            const message = document.getElementById('whatsapp-message').value;
            
            // In a real app, this would open WhatsApp with the message
           alert('Preparing WhatsApp message about ' + product + ' to ' + phone);

            closeModal('whatsapp-modal');
        }}

        function submitProduct(event) {{
            event.preventDefault();
            alert('Product listing submitted for approval!');
            closeModal('sell-modal');
        }}

        // Close modals when clicking outside
        window.onclick = function(event) {{
            if (event.target.className === 'modal') {{
                event.target.style.display = 'none';
            }}
        }}
    </script>
</body>
</html>
"""

def main():
    st.set_page_config(
        page_title="DairyMarket Hub",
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
    
    # Render the marketplace
    html(MARKETPLACE_HTML, height=1200, scrolling=True)
    
    # Streamlit components can be added here
    with st.sidebar:
        st.header("Admin Panel")
        if st.button("View Analytics"):
            st.write("Analytics dashboard would appear here")
        if st.button("Manage Listings"):
            st.write("Product management interface")

if __name__ == "__main__":

    main()