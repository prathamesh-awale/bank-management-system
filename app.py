import streamlit as st
import json
import random
import string
from pathlib import Path
from datetime import datetime
import pandas as pd
import plotly.express as px


# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="Smart Bank Management System",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================================
# DATABASE
# ==========================================================

DATABASE = "data.json"


def load_data():

    file = Path(DATABASE)

    if not file.exists():

        with open(file, "w") as f:
            json.dump([], f, indent=4)

        return []

    try:

        with open(file, "r") as f:
            data = json.load(f)

        if isinstance(data, list):
            return data

        return []

    except Exception:

        return []


def save_data(data):

    with open(DATABASE, "w") as f:
        json.dump(data, f, indent=4)


# ==========================================================
# SESSION STATE
# ==========================================================

if "bank_data" not in st.session_state:
    st.session_state.bank_data = load_data()


# ==========================================================
# ACCOUNT NUMBER
# ==========================================================

def generate_account_number():

    while True:

        letters = "".join(
            random.choices(
                string.ascii_uppercase,
                k=3
            )
        )

        numbers = "".join(
            random.choices(
                string.digits,
                k=5
            )
        )

        account_number = letters + numbers

        existing_accounts = [
            account.get("accountNo.", "")
            for account in st.session_state.bank_data
        ]

        if account_number not in existing_accounts:

            return account_number


# ==========================================================
# FIND ACCOUNT
# ==========================================================

def find_account(account_number, pin):

    for account in st.session_state.bank_data:

        try:

            if (
                str(account.get("accountNo.", "")) ==
                str(account_number)
                and
                int(account.get("pin", 0)) ==
                int(pin)
            ):

                return account

        except Exception:

            continue

    return None


# ==========================================================
# TRANSACTION
# ==========================================================

def add_transaction(
    account,
    transaction_type,
    amount
):

    if "transactions" not in account:

        account["transactions"] = []

    account["transactions"].append(
        {
            "type": transaction_type,
            "amount": float(amount),
            "date": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        }
    )


# ==========================================================
# ANIMATED UI
# ==========================================================

st.markdown(
    """
<style>

/* =========================================================
   GLOBAL
========================================================= */

.stApp {

    background:
        radial-gradient(
            circle at 20% 20%,
            rgba(37,99,235,0.16),
            transparent 30%
        ),
        radial-gradient(
            circle at 80% 80%,
            rgba(14,165,233,0.12),
            transparent 30%
        ),
        linear-gradient(
            135deg,
            #020617,
            #0f172a,
            #111827
        );

    color: white;

}


/* =========================================================
   REMOVE STREAMLIT DEFAULT TOP SPACE
========================================================= */

.block-container {

    padding-top: 2rem;
    padding-bottom: 3rem;

}


/* =========================================================
   SIDEBAR
========================================================= */

section[data-testid="stSidebar"] {

    background:
        linear-gradient(
            180deg,
            #020617,
            #0f172a,
            #111827
        );

    border-right:
        1px solid
        rgba(255,255,255,0.08);

}


/* =========================================================
   SIDEBAR TITLE
========================================================= */

section[data-testid="stSidebar"] h1 {

    color: #60a5fa;

    text-shadow:
        0 0 20px
        rgba(59,130,246,0.7);

}


/* =========================================================
   SIDEBAR RADIO
========================================================= */

section[data-testid="stSidebar"]
div[role="radiogroup"] label {

    padding: 12px;

    border-radius: 10px;

    transition:
        all 0.25s ease;

}


section[data-testid="stSidebar"]
div[role="radiogroup"] label:hover {

    background:
        rgba(59,130,246,0.15);

    transform:
        translateX(5px);

}


/* =========================================================
   MAIN HERO
========================================================= */

.hero {

    position: relative;

    overflow: hidden;

    padding: 45px;

    border-radius: 25px;

    margin-bottom: 30px;

    background:
        linear-gradient(
            135deg,
            rgba(30,64,175,0.65),
            rgba(14,116,144,0.45)
        );

    border:
        1px solid
        rgba(255,255,255,0.12);

    box-shadow:
        0 20px 60px
        rgba(0,0,0,0.35);

}


/* =========================================================
   HERO GLOW
========================================================= */

.hero::before {

    content: "";

    position: absolute;

    width: 300px;

    height: 300px;

    border-radius: 50%;

    background:
        rgba(59,130,246,0.25);

    filter: blur(80px);

    top: -150px;

    right: -100px;

    animation:
        heroGlow 5s infinite alternate;

}


@keyframes heroGlow {

    from {

        transform:
            scale(1);

    }

    to {

        transform:
            scale(1.5);

    }

}


/* =========================================================
   HERO TITLE
========================================================= */

.hero h1 {

    font-size: 52px;

    margin: 0;

    font-weight: 800;

    background:
        linear-gradient(
            90deg,
            #ffffff,
            #60a5fa,
            #22d3ee
        );

    -webkit-background-clip: text;

    -webkit-text-fill-color:
        transparent;

}


/* =========================================================
   HERO SUBTITLE
========================================================= */

.hero p {

    font-size: 18px;

    color: #dbeafe;

}


/* =========================================================
   FLOATING MONEY
========================================================= */

.money {

    position: fixed;

    z-index: 0;

    font-size: 30px;

    opacity: 0.12;

    pointer-events: none;

    animation:
        floatMoney
        linear infinite;

}


.money1 {

    left: 5%;

    animation-duration: 12s;

}


.money2 {

    left: 20%;

    animation-duration: 16s;

    animation-delay: 2s;

}


.money3 {

    left: 40%;

    animation-duration: 13s;

    animation-delay: 4s;

}


.money4 {

    left: 60%;

    animation-duration: 17s;

    animation-delay: 1s;

}


.money5 {

    left: 80%;

    animation-duration: 14s;

    animation-delay: 3s;

}


.money6 {

    left: 92%;

    animation-duration: 18s;

    animation-delay: 5s;

}


@keyframes floatMoney {

    0% {

        transform:
            translateY(110vh)
            rotate(0deg);

    }

    100% {

        transform:
            translateY(-20vh)
            rotate(360deg);

    }

}


/* =========================================================
   MOUSE SPOTLIGHT
========================================================= */

#mouse-glow {

    position: fixed;

    width: 300px;

    height: 300px;

    border-radius: 50%;

    pointer-events: none;

    z-index: 999;

    background:
        radial-gradient(
            circle,
            rgba(59,130,246,0.12),
            transparent 70%
        );

    transform:
        translate(-50%, -50%);

    transition:
        left 0.08s linear,
        top 0.08s linear;

}


/* =========================================================
   KPI CARDS
========================================================= */

.kpi-card {

    padding: 25px;

    border-radius: 20px;

    background:
        rgba(255,255,255,0.06);

    border:
        1px solid
        rgba(255,255,255,0.1);

    backdrop-filter:
        blur(15px);

    box-shadow:
        0 15px 35px
        rgba(0,0,0,0.25);

    transition:
        transform 0.3s ease,
        box-shadow 0.3s ease,
        border 0.3s ease;

}


.kpi-card:hover {

    transform:
        translateY(-10px)
        scale(1.02);

    box-shadow:
        0 25px 60px
        rgba(37,99,235,0.25);

    border:
        1px solid
        rgba(96,165,250,0.4);

}


/* =========================================================
   KPI ICON
========================================================= */

.kpi-icon {

    font-size: 35px;

}


/* =========================================================
   GLASS CARD
========================================================= */

.glass-card {

    padding: 25px;

    border-radius: 20px;

    background:
        rgba(255,255,255,0.05);

    border:
        1px solid
        rgba(255,255,255,0.1);

    backdrop-filter:
        blur(15px);

    box-shadow:
        0 15px 40px
        rgba(0,0,0,0.25);

}


/* =========================================================
   BUTTONS
========================================================= */

.stButton > button {

    border-radius: 12px;

    border:
        1px solid
        rgba(96,165,250,0.3);

    background:
        linear-gradient(
            135deg,
            #2563eb,
            #0891b2
        );

    color: white;

    font-weight: 700;

    min-height: 45px;

    transition:
        all 0.25s ease;

    box-shadow:
        0 8px 20px
        rgba(37,99,235,0.25);

}


.stButton > button:hover {

    transform:
        translateY(-3px)
        scale(1.02);

    box-shadow:
        0 15px 35px
        rgba(37,99,235,0.45);

}


.stButton > button:active {

    transform:
        scale(0.96);

}


/* =========================================================
   INPUTS
========================================================= */

.stTextInput input,
.stNumberInput input {

    border-radius: 10px;

    background:
        rgba(255,255,255,0.06);

    color: white;

    border:
        1px solid
        rgba(255,255,255,0.12);

}


/* =========================================================
   SELECTBOX
========================================================= */

.stSelectbox div {

    border-radius: 10px;

}


/* =========================================================
   METRIC
========================================================= */

[data-testid="stMetric"] {

    background:
        rgba(255,255,255,0.05);

    padding: 20px;

    border-radius: 15px;

    border:
        1px solid
        rgba(255,255,255,0.08);

    transition:
        transform 0.3s ease;

}


[data-testid="stMetric"]:hover {

    transform:
        translateY(-5px);

}


/* =========================================================
   DATAFRAME
========================================================= */

[data-testid="stDataFrame"] {

    border-radius: 15px;

    overflow: hidden;

}


/* =========================================================
   DIVIDER
========================================================= */

hr {

    border-color:
        rgba(255,255,255,0.08);

}


/* =========================================================
   DEVELOPER CARD
========================================================= */

.developer {

    padding: 40px;

    border-radius: 25px;

    background:
        linear-gradient(
            135deg,
            rgba(37,99,235,0.35),
            rgba(8,145,178,0.25)
        );

    border:
        1px solid
        rgba(96,165,250,0.25);

    box-shadow:
        0 25px 60px
        rgba(0,0,0,0.3);

}


.developer h1 {

    font-size: 42px;

}


/* =========================================================
   STATUS BADGE
========================================================= */

.status {

    display: inline-block;

    padding: 7px 14px;

    border-radius: 20px;

    background:
        rgba(34,197,94,0.15);

    color:
        #4ade80;

    border:
        1px solid
        rgba(34,197,94,0.3);

    animation:
        pulse 2s infinite;

}


@keyframes pulse {

    0% {

        box-shadow:
            0 0 0 0
            rgba(34,197,94,0.4);

    }

    70% {

        box-shadow:
            0 0 0 12px
            rgba(34,197,94,0);

    }

    100% {

        box-shadow:
            0 0 0 0
            rgba(34,197,94,0);

    }

}

</style>


<!-- FLOATING MONEY -->

<div class="money money1">₹</div>

<div class="money money2">💰</div>

<div class="money money3">₹</div>

<div class="money money4">💵</div>

<div class="money money5">₹</div>

<div class="money money6">💰</div>


<!-- MOUSE GLOW -->

<div id="mouse-glow"></div>


<script>

document.addEventListener(
    "mousemove",
    function(event) {

        const glow =
            document.getElementById(
                "mouse-glow"
            );

        if (glow) {

            glow.style.left =
                event.clientX + "px";

            glow.style.top =
                event.clientY + "px";

        }

    }
);

</script>
""",
    unsafe_allow_html=True
)


# ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:

    st.markdown(
        "# 🏦 Prathamesh Bank"
    )

    st.caption(
        "Interactive FinTech System"
    )

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "🏠 Dashboard",
            "➕ Create Account",
            "💰 Deposit Money",
            "💸 Withdraw Money",
            "👤 Account Details",
            "✏️ Update Account",
            "🗑️ Delete Account",
            "📊 Analytics",
            "👨‍💻 Developer"
        ]
    )

    st.divider()

    st.markdown(
        '<span class="status">● SYSTEM ONLINE</span>',
        unsafe_allow_html=True
    )

    st.divider()

    st.caption(
        "Python • Streamlit • Plotly"
    )


# ==========================================================
# DASHBOARD
# ==========================================================

if page == "🏠 Dashboard":

    st.markdown(
        """
        <div class="hero">

        <h1>🏦 Prathamesh Bank</h1>

        <p>
        Smart Banking • Secure Transactions •
        Interactive Analytics
        </p>

        <p>
        Welcome to your modern digital banking
        management system.
        </p>

        </div>
        """,
        unsafe_allow_html=True
    )


    data = st.session_state.bank_data


    total_accounts = len(data)


    total_balance = sum(
        float(
            account.get(
                "balance",
                0
            )
        )
        for account in data
    )


    total_deposits = 0

    total_withdrawals = 0

    total_transactions = 0


    for account in data:

        for transaction in account.get(
            "transactions",
            []
        ):

            total_transactions += 1

            if transaction.get("type") == "Deposit":

                total_deposits += float(
                    transaction.get(
                        "amount",
                        0
                    )
                )

            elif transaction.get("type") == "Withdrawal":

                total_withdrawals += float(
                    transaction.get(
                        "amount",
                        0
                    )
                )


    # ======================================================
    # KPI
    # ======================================================

    col1, col2, col3, col4 = st.columns(4)


    with col1:

        st.markdown(
            """
            <div class="kpi-card">

            <div class="kpi-icon">👥</div>

            <h3>Total Accounts</h3>

            <h1>{}</h1>

            </div>
            """.format(
                total_accounts
            ),
            unsafe_allow_html=True
        )


    with col2:

        st.markdown(
            """
            <div class="kpi-card">

            <div class="kpi-icon">💰</div>

            <h3>Total Balance</h3>

            <h1>₹{:,.0f}</h1>

            </div>
            """.format(
                total_balance
            ),
            unsafe_allow_html=True
        )


    with col3:

        st.markdown(
            """
            <div class="kpi-card">

            <div class="kpi-icon">📥</div>

            <h3>Deposits</h3>

            <h1>₹{:,.0f}</h1>

            </div>
            """.format(
                total_deposits
            ),
            unsafe_allow_html=True
        )


    with col4:

        st.markdown(
            """
            <div class="kpi-card">

            <div class="kpi-icon">🔄</div>

            <h3>Transactions</h3>

            <h1>{}</h1>

            </div>
            """.format(
                total_transactions
            ),
            unsafe_allow_html=True
        )


    st.write("")

    st.subheader(
        "📊 Account Overview"
    )


    if data:

        rows = []

        for account in data:

            rows.append(
                {
                    "Account":
                    account.get(
                        "accountNo.",
                        "Unknown"
                    ),

                    "Customer":
                    account.get(
                        "name",
                        "Unknown"
                    ),

                    "Balance":
                    float(
                        account.get(
                            "balance",
                            0
                        )
                    )
                }
            )


        df = pd.DataFrame(rows)


        fig = px.bar(
            df,
            x="Account",
            y="Balance",
            color="Balance",
            hover_data=["Customer"],
            text_auto=True
        )


        fig.update_layout(
            template="plotly_dark",
            height=450,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )


        st.plotly_chart(
            fig,
            use_container_width=True
        )


    else:

        st.info(
            "💡 No accounts yet. "
            "Create your first account from the sidebar."
        )


# ==========================================================
# CREATE ACCOUNT
# ==========================================================

elif page == "➕ Create Account":

    st.title(
        "➕ Create New Account"
    )

    st.write(
        "Open a new customer bank account."
    )

    st.divider()


    with st.form(
        "create_account"
    ):

        col1, col2 = st.columns(2)


        with col1:

            name = st.text_input(
                "👤 Full Name"
            )

            age = st.number_input(
                "🎂 Age",
                min_value=1,
                max_value=100,
                value=18
            )


        with col2:

            email = st.text_input(
                "📧 Email"
            )

            pin = st.text_input(
                "🔐 4 Digit PIN",
                type="password",
                max_chars=4
            )


        submit = st.form_submit_button(
            "🚀 CREATE ACCOUNT",
            use_container_width=True
        )


    if submit:

        if not name.strip():

            st.error(
                "Please enter your name."
            )

        elif age < 18:

            st.error(
                "Customer must be 18 or older."
            )

        elif "@" not in email:

            st.error(
                "Please enter a valid email."
            )

        elif not pin.isdigit() or len(pin) != 4:

            st.error(
                "PIN must contain exactly 4 digits."
            )

        else:

            account_number = (
                generate_account_number()
            )


            account = {

                "name":
                    name.strip(),

                "age":
                    int(age),

                "email":
                    email.strip(),

                "pin":
                    int(pin),

                "accountNo.":
                    account_number,

                "balance":
                    0,

                "transactions":
                    []

            }


            st.session_state.bank_data.append(
                account
            )


            save_data(
                st.session_state.bank_data
            )


            st.balloons()


            st.success(
                "🎉 Account created successfully!"
            )


            col1, col2, col3 = st.columns(3)


            with col1:

                st.metric(
                    "Customer",
                    name
                )


            with col2:

                st.metric(
                    "Account Number",
                    account_number
                )


            with col3:

                st.metric(
                    "Balance",
                    "₹0"
                )


            st.warning(
                "🔐 Save your account number securely."
            )


# ==========================================================
# DEPOSIT
# ==========================================================

elif page == "💰 Deposit Money":

    st.title(
        "💰 Deposit Money"
    )

    st.write(
        "Add money to an existing account."
    )

    st.divider()


    with st.form(
        "deposit_form"
    ):

        account_number = st.text_input(
            "🏦 Account Number"
        )

        pin = st.text_input(
            "🔐 PIN",
            type="password"
        )

        amount = st.number_input(
            "💰 Amount",
            min_value=1.0,
            max_value=10000.0,
            value=100.0,
            step=100.0
        )


        submit = st.form_submit_button(
            "💰 DEPOSIT MONEY",
            use_container_width=True
        )


    if submit:

        if not pin.isdigit():

            st.error(
                "Invalid PIN."
            )

        else:

            account = find_account(
                account_number.strip(),
                int(pin)
            )


            if account is None:

                st.error(
                    "❌ Invalid account or PIN."
                )

            else:

                account["balance"] = (
                    float(
                        account.get(
                            "balance",
                            0
                        )
                    )
                    + amount
                )


                add_transaction(
                    account,
                    "Deposit",
                    amount
                )


                save_data(
                    st.session_state.bank_data
                )


                st.balloons()


                st.success(
                    f"💰 ₹{amount:,.2f} deposited successfully!"
                )


                st.metric(
                    "New Balance",
                    f"₹{account['balance']:,.2f}"
                )


# ==========================================================
# WITHDRAW
# ==========================================================

elif page == "💸 Withdraw Money":

    st.title(
        "💸 Withdraw Money"
    )

    st.write(
        "Withdraw money from your account."
    )

    st.divider()


    with st.form(
        "withdraw_form"
    ):

        account_number = st.text_input(
            "🏦 Account Number"
        )

        pin = st.text_input(
            "🔐 PIN",
            type="password"
        )

        amount = st.number_input(
            "💸 Amount",
            min_value=1.0,
            value=100.0,
            step=100.0
        )


        submit = st.form_submit_button(
            "💸 WITHDRAW MONEY",
            use_container_width=True
        )


    if submit:

        if not pin.isdigit():

            st.error(
                "Invalid PIN."
            )

        else:

            account = find_account(
                account_number.strip(),
                int(pin)
            )


            if account is None:

                st.error(
                    "❌ Invalid account or PIN."
                )


            elif amount > float(
                account.get(
                    "balance",
                    0
                )
            ):

                st.error(
                    "❌ Insufficient balance."
                )


            else:

                account["balance"] = (
                    float(
                        account.get(
                            "balance",
                            0
                        )
                    )
                    - amount
                )


                add_transaction(
                    account,
                    "Withdrawal",
                    amount
                )


                save_data(
                    st.session_state.bank_data
                )


                st.success(
                    f"💸 ₹{amount:,.2f} withdrawn successfully!"
                )


                st.metric(
                    "Remaining Balance",
                    f"₹{account['balance']:,.2f}"
                )


# ==========================================================
# ACCOUNT DETAILS
# ==========================================================

elif page == "👤 Account Details":

    st.title(
        "👤 Account Details"
    )

    st.write(
        "Verify your account to view details."
    )

    st.divider()


    account_number = st.text_input(
        "Account Number"
    )

    pin = st.text_input(
        "PIN",
        type="password"
    )


    if st.button(
        "🔍 VIEW ACCOUNT",
        use_container_width=True
    ):

        if pin.isdigit():

            account = find_account(
                account_number.strip(),
                int(pin)
            )


            if account:

                st.success(
                    "✅ Account verified."
                )


                col1, col2 = st.columns(2)


                with col1:

                    st.markdown(
                        """
                        <div class="glass-card">

                        <h2>👤 Customer</h2>

                        <p><b>Name:</b> {}</p>

                        <p><b>Age:</b> {}</p>

                        <p><b>Email:</b> {}</p>

                        <p><b>Account:</b> {}</p>

                        </div>
                        """.format(
                            account.get(
                                "name",
                                ""
                            ),
                            account.get(
                                "age",
                                ""
                            ),
                            account.get(
                                "email",
                                ""
                            ),
                            account.get(
                                "accountNo.",
                                ""
                            )
                        ),
                        unsafe_allow_html=True
                    )


                with col2:

                    st.markdown(
                        """
                        <div class="glass-card">

                        <h2>💰 Balance</h2>

                        <h1>₹{:,.2f}</h1>

                        <p>Available Balance</p>

                        </div>
                        """.format(
                            float(
                                account.get(
                                    "balance",
                                    0
                                )
                            )
                        ),
                        unsafe_allow_html=True
                    )


                st.divider()


                st.subheader(
                    "📜 Transaction History"
                )


                transactions = account.get(
                    "transactions",
                    []
                )


                if transactions:

                    transaction_df = pd.DataFrame(
                        transactions
                    )


                    st.dataframe(
                        transaction_df,
                        use_container_width=True,
                        hide_index=True
                    )

                else:

                    st.info(
                        "No transactions yet."
                    )

            else:

                st.error(
                    "❌ Invalid account or PIN."
                )

        else:

            st.error(
                "Enter a valid PIN."
            )


# ==========================================================
# UPDATE ACCOUNT
# ==========================================================

elif page == "✏️ Update Account":

    st.title(
        "✏️ Update Account"
    )

    account_number = st.text_input(
        "Account Number"
    )

    current_pin = st.text_input(
        "Current PIN",
        type="password"
    )


    if st.button(
        "🔍 VERIFY ACCOUNT",
        use_container_width=True
    ):

        if current_pin.isdigit():

            account = find_account(
                account_number.strip(),
                int(current_pin)
            )


            if account:

                st.session_state.edit_account = (
                    account
                )

                st.success(
                    "Account verified."
                )

            else:

                st.error(
                    "Account not found."
                )


    if "edit_account" in st.session_state:

        account = st.session_state.edit_account


        st.divider()


        with st.form(
            "update_form"
        ):

            new_name = st.text_input(
                "Name",
                value=account.get(
                    "name",
                    ""
                )
            )


            new_email = st.text_input(
                "Email",
                value=account.get(
                    "email",
                    ""
                )
            )


            new_pin = st.text_input(
                "New PIN",
                type="password",
                max_chars=4
            )


            submit = st.form_submit_button(
                "💾 SAVE CHANGES",
                use_container_width=True
            )


        if submit:

            if not new_name.strip():

                st.error(
                    "Name cannot be empty."
                )

            elif "@" not in new_email:

                st.error(
                    "Enter a valid email."
                )

            elif new_pin and (
                not new_pin.isdigit()
                or len(new_pin) != 4
            ):

                st.error(
                    "PIN must contain 4 digits."
                )

            else:

                account["name"] = (
                    new_name.strip()
                )

                account["email"] = (
                    new_email.strip()
                )


                if new_pin:

                    account["pin"] = (
                        int(new_pin)
                    )


                save_data(
                    st.session_state.bank_data
                )


                st.success(
                    "✅ Account updated successfully!"
                )


# ==========================================================
# DELETE
# ==========================================================

elif page == "🗑️ Delete Account":

    st.title(
        "🗑️ Delete Account"
    )

    st.warning(
        "⚠️ This action cannot be undone."
    )


    account_number = st.text_input(
        "Account Number"
    )

    pin = st.text_input(
        "PIN",
        type="password"
    )


    if st.button(
        "🔍 VERIFY ACCOUNT",
        use_container_width=True
    ):

        if pin.isdigit():

            account = find_account(
                account_number.strip(),
                int(pin)
            )


            if account:

                st.session_state.delete_account = (
                    account
                )

                st.success(
                    "Account verified."
                )

            else:

                st.error(
                    "Account not found."
                )


    if "delete_account" in st.session_state:

        account = (
            st.session_state.delete_account
        )


        st.error(
            f"Account Holder: "
            f"{account.get('name', '')}"
        )


        confirm = st.checkbox(
            "I understand that this account will be permanently deleted."
        )


        if confirm:

            if st.button(
                "🗑️ DELETE ACCOUNT",
                type="primary",
                use_container_width=True
            ):

                st.session_state.bank_data.remove(
                    account
                )


                save_data(
                    st.session_state.bank_data
                )


                del st.session_state.delete_account


                st.success(
                    "Account deleted successfully."
                )


                st.rerun()


# ==========================================================
# ANALYTICS
# ==========================================================

elif page == "📊 Analytics":

    st.title(
        "📊 Banking Analytics"
    )

    st.write(
        "Explore your banking data through interactive visualizations."
    )

    st.divider()


    data = st.session_state.bank_data


    if not data:

        st.info(
            "Create accounts and transactions "
            "to generate analytics."
        )


    else:

        total_balance = sum(
            float(
                account.get(
                    "balance",
                    0
                )
            )
            for account in data
        )


        average_balance = (
            total_balance / len(data)
        )


        highest_balance = max(
            float(
                account.get(
                    "balance",
                    0
                )
            )
            for account in data
        )


        col1, col2, col3 = st.columns(3)


        with col1:

            st.metric(
                "💰 Total Balance",
                f"₹{total_balance:,.2f}"
            )


        with col2:

            st.metric(
                "📊 Average Balance",
                f"₹{average_balance:,.2f}"
            )


        with col3:

            st.metric(
                "🏆 Highest Balance",
                f"₹{highest_balance:,.2f}"
            )


        st.divider()


        balance_rows = []


        for account in data:

            balance_rows.append(
                {
                    "Account":
                    account.get(
                        "accountNo.",
                        "Unknown"
                    ),

                    "Name":
                    account.get(
                        "name",
                        "Unknown"
                    ),

                    "Balance":
                    float(
                        account.get(
                            "balance",
                            0
                        )
                    )
                }
            )


        balance_df = pd.DataFrame(
            balance_rows
        )


        st.subheader(
            "💰 Account Balance Distribution"
        )


        fig1 = px.bar(
            balance_df,
            x="Account",
            y="Balance",
            color="Balance",
            hover_data=["Name"],
            text_auto=True
        )


        fig1.update_layout(
            template="plotly_dark",
            height=450,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )


        st.plotly_chart(
            fig1,
            use_container_width=True
        )


        # TRANSACTIONS

        transactions = []


        for account in data:

            for transaction in account.get(
                "transactions",
                []
            ):

                transactions.append(
                    {
                        "Account":
                        account.get(
                            "accountNo.",
                            "Unknown"
                        ),

                        "Type":
                        transaction.get(
                            "type",
                            "Unknown"
                        ),

                        "Amount":
                        float(
                            transaction.get(
                                "amount",
                                0
                            )
                        ),

                        "Date":
                        transaction.get(
                            "date",
                            ""
                        )
                    }
                )


        if transactions:

            transaction_df = pd.DataFrame(
                transactions
            )


            st.subheader(
                "🔄 Deposit vs Withdrawal"
            )


            summary = (
                transaction_df
                .groupby("Type")["Amount"]
                .sum()
                .reset_index()
            )


            fig2 = px.pie(
                summary,
                names="Type",
                values="Amount",
                hole=0.5
            )


            fig2.update_layout(
                template="plotly_dark",
                height=450,
                paper_bgcolor="rgba(0,0,0,0)"
            )


            st.plotly_chart(
                fig2,
                use_container_width=True
            )


            st.subheader(
                "📈 Transaction Activity"
            )


            transaction_df["Date"] = pd.to_datetime(
                transaction_df["Date"]
            )


            fig3 = px.line(
                transaction_df,
                x="Date",
                y="Amount",
                color="Type",
                markers=True,
                hover_data=["Account"]
            )


            fig3.update_layout(
                template="plotly_dark",
                height=450,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)"
            )


            st.plotly_chart(
                fig3,
                use_container_width=True
            )


# ==========================================================
# DEVELOPER
# ==========================================================

elif page == "👨‍💻 Developer":

    st.title(
        "👨‍💻 Developer Profile"
    )

    st.divider()


    st.markdown(
        """
        <div class="developer">

        <h1>Prathamesh Awale</h1>

        <h3>
        M.Tech Computer Engineering
        </h3>

        <p>
        Vidyalankar Institute of Technology, Mumbai
        </p>

        <p>
        Python • Data Analytics • Machine Learning •
        Power BI • SQL
        </p>

        <br>

        <span class="status">
        ● DEVELOPER
        </span>

        </div>
        """,
        unsafe_allow_html=True
    )


    st.divider()


    st.subheader(
        "🚀 About The Project"
    )


    st.write(
        """
        The Bank Management System was initially developed
        from scratch using Python. It was then transformed
        into an interactive web-based banking application
        using Streamlit.

        The application provides account management,
        deposits, withdrawals, transaction history,
        persistent JSON storage and interactive financial
        analytics.
        """
    )


    st.subheader(
        "🛠️ Technology Stack"
    )


    col1, col2, col3, col4 = st.columns(4)


    with col1:

        st.markdown(
            "### 🐍 Python\nCore Programming"
        )


    with col2:

        st.markdown(
            "### 🎨 Streamlit\nWeb Application"
        )


    with col3:

        st.markdown(
            "### 📊 Plotly\nData Visualization"
        )


    with col4:

        st.markdown(
            "### 💾 JSON\nData Storage"
        )


    st.divider()


    st.subheader(
        "⭐ Project Features"
    )


    features = [

        "Account Creation",

        "PIN Verification",

        "Deposit Money",

        "Withdraw Money",

        "Account Management",

        "Transaction History",

        "Dynamic Analytics",

        "Interactive Charts",

        "JSON Data Persistence",

        "Animated FinTech UI"

    ]


    for feature in features:

        st.write(
            f"✅ {feature}"
        )


    st.divider()


    st.caption(
        "Developed by Prathamesh Awale | "
        "M.Tech Computer Engineering | "
        "VIT Mumbai"
    )