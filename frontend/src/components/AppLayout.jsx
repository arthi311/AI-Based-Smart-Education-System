import { NavLink, useNavigate } from "react-router-dom";
import { useContext } from "react";
import { AuthContext } from "../App";

export default function AppLayout({ children }) {
  const { userName, logout } = useContext(AuthContext);
  const navigate = useNavigate();

  const onLogout = () => {
    logout();
    navigate("/auth");
  };

  return (
    <div className="layout">
      <aside className="sidebar">
        <div className="brand-block">
          <div className="brand-mark">SE</div>
          <div>
            <h2>Smart Education</h2>
            <p className="muted">Hi, {userName || "Student"}</p>
          </div>
        </div>
        <nav>
          <NavLink to="/dashboard"><span>Dashboard</span></NavLink>
          <NavLink to="/quiz"><span>Quiz</span></NavLink>
          <NavLink to="/scores"><span>Score Board</span></NavLink>
          <NavLink to="/key-concepts"><span>Key Concepts</span></NavLink>
          <NavLink to="/previous-papers"><span>Previous Papers</span></NavLink>
        </nav>
        <button className="danger logout-btn" onClick={onLogout}>
          Logout
        </button>
      </aside>
      <main className="content">{children}</main>
    </div>
  );
}
