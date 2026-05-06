import streamlit as st
from datetime import datetime
import calendar

# Initialize session state
if 'milk_data' not in st.session_state:
    st.session_state.milk_data = {}
if 'total_liters_sold' not in st.session_state:
    st.session_state.total_liters_sold = 0
if 'selected_date' not in st.session_state:
    st.session_state.selected_date = ""
if 'current_view' not in st.session_state:
    st.session_state.current_view = "calendar"  # calendar | form | summary | companies
if 'earnings' not in st.session_state:
    st.session_state.earnings = None

# Company data
COMPANIES = [
    {"name": "DairyBest Ltd.", "price": 32},
    {"name": "FreshFarm Co.", "price": 30},
    {"name": "Village Milk Union", "price": 28}
]

def main():
    st.set_page_config(page_title="Milk Sale Calendar", layout="centered")
    
    # Navigation based on current view
    if st.session_state.current_view == "calendar":
        show_calendar()
    elif st.session_state.current_view == "form":
        show_milk_form()
    elif st.session_state.current_view == "summary":
        show_summary()
    elif st.session_state.current_view == "companies":
        show_companies()

def show_calendar():
    st.title("🐄 Milk Sale Calendar")
    
    # Month/Year selection
    today = datetime.now()
    col1, col2 = st.columns(2)
    with col1:
        month = st.selectbox(
            "Month",
            [datetime(today.year, m, 1).strftime('%B') for m in range(1, 13)],
            index=today.month-1
        )
    with col2:
        year = st.selectbox(
            "Year",
            range(today.year-5, today.year+6),
            index=5
        )
    
    # Generate calendar
    month_num = [datetime(today.year, m, 1).strftime('%B') for m in range(1, 13)].index(month) + 1
    cal_data = calendar.monthcalendar(year, month_num)
    
    # Display calendar
    st.write(f"### {month} {year}")
    
    # Day headers
    cols = st.columns(7)
    days = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']
    for i, day in enumerate(days):
        cols[i].write(f"**{day}**")
    
    # Calendar days
    for week in cal_data:
        cols = st.columns(7)
        for i, day in enumerate(week):
            if day != 0:
                date_str = f"{year}-{month_num}-{day}"
                with cols[i]:
                    if st.button(str(day), key=f"day_{day}"):
                        st.session_state.selected_date = date_str
                        st.session_state.current_view = "form"
                        st.rerun()
                    
                    # Show existing data
                    if date_str in st.session_state.milk_data:
                        data = st.session_state.milk_data[date_str]
                        st.caption(f"{data['liters']}L ({data['timing'][0]})")
    
    if st.button("View Monthly Summary"):
        st.session_state.current_view = "summary"
        st.rerun()

def show_milk_form():
    st.title("📝 Record Milk Sale")
    st.write(f"### Selling Milk on {st.session_state.selected_date}")
    
    with st.form("milk_form"):
        timing = st.selectbox(
            "Milk Timing",
            ["Morning", "Evening"],
            index=0 if st.session_state.selected_date not in st.session_state.milk_data else 
                 (0 if st.session_state.milk_data[st.session_state.selected_date]['timing'] == 'Morning' else 1)
        )
        
        # Get default value for liters, ensuring it's at least 0.1
        default_liters = st.session_state.milk_data.get(st.session_state.selected_date, {}).get('liters', 0.1)
        if default_liters < 0.1:
            default_liters = 0.1
            
        liters = st.number_input(
            "Liters to Sell",
            min_value=0.1,
            step=0.1,
            value=default_liters
        )
        
        location = st.text_input(
            "Nearby Delivery Location",
            value=st.session_state.milk_data.get(st.session_state.selected_date, {}).get('location', '')
        )
        
        farmer_name = st.text_input(
            "Your Name (optional)",
            value=st.session_state.milk_data.get(st.session_state.selected_date, {}).get('farmerName', '')
        )
        
        submitted = st.form_submit_button("Submit")
        if submitted:
            if not location:
                st.error("Please enter delivery location")
            else:
                st.session_state.milk_data[st.session_state.selected_date] = {
                    'timing': timing,
                    'liters': liters,
                    'location': location,
                    'farmerName': farmer_name
                }
                st.success("Milk sale recorded!")
                st.session_state.current_view = "calendar"
                st.rerun()
    
    if st.button("← Back to Calendar"):
        st.session_state.current_view = "calendar"
        st.rerun()

def show_summary():
    st.title("📊 Monthly Summary")
    
    # Calculate total liters
    total = sum(entry['liters'] for entry in st.session_state.milk_data.values())
    st.session_state.total_liters_sold = total
    
    # Display all sales
    if st.session_state.milk_data:
        st.write("### Sales Records")
        for date, entry in st.session_state.milk_data.items():
            st.write(f"**{date}**: {entry['liters']}L ({entry['timing']}) - {entry.get('farmerName', 'Anonymous')}")
        
        st.metric("Total Milk Sold", f"{total} Liters")
    else:
        st.info("No milk sale data yet for this month")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← Back to Calendar"):
            st.session_state.current_view = "calendar"
            st.rerun()
    with col2:
        if st.button("View Companies →"):
            st.session_state.current_view = "companies"
            st.rerun()

def show_companies():
    st.title("🏢 Select Company")
    
    st.write("### Available Milk Companies")
    for company in COMPANIES:
        if st.button(f"{company['name']} - ₹{company['price']}/L"):
            st.session_state.earnings = st.session_state.total_liters_sold * company['price']
            st.rerun()
    
    if st.session_state.earnings is not None:
        st.success(f"### Total Earnings: ₹{st.session_state.earnings:.2f}")
    
    if st.button("← Back to Summary"):
        st.session_state.current_view = "summary"
        st.rerun()

if __name__ == "__main__":
    main()