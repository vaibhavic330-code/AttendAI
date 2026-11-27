
import streamlit as st

def main():

    st.set_page_config(
        page_title="SnapClass - Making Attendance faster using AI",
        page_icon="https://i.ibb.co/YTYGn5qV/logo.png",
        layout="wide"
    )

    # Initialize session state
    if "login_type" not in st.session_state:
        st.session_state["login_type"] = None

    # FRONTEND PREVIEW MODE
    if st.session_state["login_type"] is None:

        from src.screens.home_screen import home_screen
        home_screen()

    elif st.session_state["login_type"] == "teacher":

        from src.screens.teacher_screen import teacher_screen
        teacher_screen()

    elif st.session_state["login_type"] == "student":

        from src.screens.student_screen import student_screen
        student_screen()

    # Auto enrollment only when needed
    join_code = st.query_params.get("join-code")

    if join_code:
        if st.session_state.login_type != "student":
            st.session_state.login_type = "student"
            st.rerun()

        if (
            st.session_state.get("is_logged_in")
            and st.session_state.get("user_role") == "student"
        ):
            from src.components.dialog_auto_enroll import auto_enroll_dialog
            auto_enroll_dialog(join_code)


if __name__ == "__main__":
    main()
