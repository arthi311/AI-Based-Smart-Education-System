import { useContext, useState } from "react";
import { useNavigate } from "react-router-dom";
import { apiRequest } from "../api";
import { AuthContext } from "../App";

export default function AuthPage() {
  const [isSignup, setIsSignup] = useState(false);
  const [form, setForm] = useState({ name: "", email: "", password: "" });
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const { login } = useContext(AuthContext);
  const navigate = useNavigate();

  const onChange = (e) => setForm((s) => ({ ...s, [e.target.name]: e.target.value }));

  const onSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setLoading(true);
    try {
      const endpoint = isSignup ? "/auth/signup" : "/auth/login";
      const payload = isSignup ? form : { email: form.email, password: form.password };
      const data = await apiRequest(endpoint, { method: "POST", body: payload });
      login(data.access_token, data.user_name);
      navigate("/dashboard");
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="auth-wrap">
      <form className="auth-card" onSubmit={onSubmit}>
        <p className="auth-kicker">AI-Powered Learning Platform</p>
        <h1>{isSignup ? "Create your account" : "Welcome back"}</h1>
        <p className="subtitle">Smart Education – AI Based Student Learning Assistant</p>
        {isSignup && (
          <input name="name" placeholder="Name" value={form.name} onChange={onChange} required />
        )}
        <input
          name="email"
          type="email"
          placeholder="student1@gmail.com"
          value={form.email}
          onChange={onChange}
          required
        />
        <input
          name="password"
          type="password"
          placeholder="Password"
          value={form.password}
          onChange={onChange}
          required
        />
        {error && <p className="error">{error}</p>}
        <button type="submit" disabled={loading}>
          {loading ? "Please wait..." : isSignup ? "Signup" : "Login"}
        </button>
        <p className="auth-footnote">Secure login • Personalized dashboard • Smarter prep</p>
        <p className="switch">
          {isSignup ? "Already have an account?" : "New here?"}
          <button type="button" className="link-btn" onClick={() => setIsSignup((s) => !s)}>
            {isSignup ? "Login" : "Signup"}
          </button>
        </p>
      </form>
    </div>
  );
}
