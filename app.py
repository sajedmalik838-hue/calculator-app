import streamlit as st
import time
from calculator import Calculator

# Page configuration
st.set_page_config(
    page_title="Simple Calculator",
    page_icon="🧮",
    layout="wide"
)

# Initialize calculator
if 'calculator' not in st.session_state:
    st.session_state.calculator = Calculator()
    st.session_state.history = []
    st.session_state.result = 0

# Custom CSS for styling
st.markdown("""
<style>
    .stButton > button {
        width: 100%;
        height: 60px;
        font-size: 20px;
        font-weight: bold;
    }
    .result-box {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        font-size: 24px;
        text-align: right;
        margin-bottom: 20px;
    }
    .history-box {
        background-color: #f8f9fa;
        padding: 15px;
        border-radius: 10px;
        max-height: 300px;
        overflow-y: auto;
    }
</style>
""", unsafe_allow_html=True)

# Title
st.title("🧮 Simple Calculator")
st.markdown("---")

# Create columns for layout
col1, col2 = st.columns([2, 1])

with col1:
    # Display current result
    st.markdown(f'<div class="result-box">Result: <b>{st.session_state.result}</b></div>', 
                unsafe_allow_html=True)
    
    # Create calculator layout
    cols = st.columns(4)
    
    with cols[0]:
        num1 = st.number_input("First Number", value=0.0, step=1.0, key="num1")
    
    with cols[1]:
        num2 = st.number_input("Second Number", value=0.0, step=1.0, key="num2")
    
    with cols[2]:
        operation = st.selectbox(
            "Operation",
            ["Addition", "Subtraction", "Multiplication", "Division", "Power"]
        )
    
    with cols[3]:
        st.markdown("<br>", unsafe_allow_html=True)
        calculate_btn = st.button("Calculate", type="primary", use_container_width=True)
    
    # Operation buttons in a grid
    st.markdown("### Quick Operations")
    op_cols = st.columns(5)
    
    with op_cols[0]:
        if st.button("➕ Add", use_container_width=True):
            try:
                result = st.session_state.calculator.add(num1, num2)
                st.session_state.result = result
                st.rerun()
            except Exception as e:
                st.error(f"Error: {e}")
    
    with op_cols[1]:
        if st.button("➖ Subtract", use_container_width=True):
            try:
                result = st.session_state.calculator.subtract(num1, num2)
                st.session_state.result = result
                st.rerun()
            except Exception as e:
                st.error(f"Error: {e}")
    
    with op_cols[2]:
        if st.button("✖️ Multiply", use_container_width=True):
            try:
                result = st.session_state.calculator.multiply(num1, num2)
                st.session_state.result = result
                st.rerun()
            except Exception as e:
                st.error(f"Error: {e}")
    
    with op_cols[3]:
        if st.button("➗ Divide", use_container_width=True):
            try:
                result = st.session_state.calculator.divide(num1, num2)
                st.session_state.result = result
                st.rerun()
            except Exception as e:
                st.error(f"Error: {e}")
    
    with op_cols[4]:
        if st.button("💪 Power", use_container_width=True):
            try:
                result = st.session_state.calculator.power(num1, num2)
                st.session_state.result = result
                st.rerun()
            except Exception as e:
                st.error(f"Error: {e}")
    
    # Calculate button handler
    if calculate_btn:
        with st.spinner("Calculating..."):
            time.sleep(0.5)  # Simulate processing
            
            try:
                if operation == "Addition":
                    result = st.session_state.calculator.add(num1, num2)
                elif operation == "Subtraction":
                    result = st.session_state.calculator.subtract(num1, num2)
                elif operation == "Multiplication":
                    result = st.session_state.calculator.multiply(num1, num2)
                elif operation == "Division":
                    result = st.session_state.calculator.divide(num1, num2)
                elif operation == "Power":
                    result = st.session_state.calculator.power(num1, num2)
                
                st.session_state.result = result
                st.success(f"Result: {result}")
                
                # Auto-rerun to update display
                st.rerun()
                
            except ValueError as e:
                st.error(f"Error: {e}")
            except Exception as e:
                st.error(f"An error occurred: {e}")

with col2:
    # History section
    st.markdown("### 📜 Calculation History")
    
    if st.button("Clear History", type="secondary"):
        st.session_state.calculator.clear_history()
        st.rerun()
    
    history = st.session_state.calculator.get_history()
    
    if history:
        st.markdown('<div class="history-box">', unsafe_allow_html=True)
        for i, calc in enumerate(reversed(history[-10:]), 1):
            st.write(f"{i}. {calc}")
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.info("No calculations yet. Perform some operations to see history here.")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center">
    <p>Simple Calculator App | Built with Streamlit</p>
</div>
""", unsafe_allow_html=True)