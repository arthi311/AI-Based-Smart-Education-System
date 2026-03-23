import { Navigate, Route, Routes } from "react-router-dom";
import { createContext, useEffect, useMemo, useState } from "react";
import AuthPage from "./pages/AuthPage";
import DashboardPage from "./pages/DashboardPage";
import QuizPage from "./pages/QuizPage";
import ScoreBoardPage from "./pages/ScoreBoardPage";
import KeyConceptsPage from "./pages/KeyConceptsPage";
import PreviousPapersPage from "./pages/PreviousPapersPage";
import AppLayout from "./components/AppLayout";
import { apiRequest } from "./api";

export const AuthContext = createContext(null);

function ProtectedRoute({ children }) {
  const token = localStorage.getItem("token");
  if (!token) return <Navigate to="/auth" replace />;
  return children;
}

export default function App() {
  const [token, setToken] = useState(localStorage.getItem("token") || "");
  const [userName, setUserName] = useState(localStorage.getItem("userName") || "");

  useEffect(() => {
    if (!token) return;
    apiRequest("/me", { token })
      .then((data) => {
        setUserName(data.name);
        localStorage.setItem("userName", data.name);
      })
      .catch(() => {
        logout();
      });
  }, [token]);

  const login = (nextToken, nextName) => {
    setToken(nextToken);
    setUserName(nextName);
    localStorage.setItem("token", nextToken);
    localStorage.setItem("userName", nextName);
  };

  const logout = () => {
    setToken("");
    setUserName("");
    localStorage.removeItem("token");
    localStorage.removeItem("userName");
  };

  const authValue = useMemo(() => ({ token, userName, login, logout }), [token, userName]);

  return (
    <AuthContext.Provider value={authValue}>
      <Routes>
        <Route path="/" element={<Navigate to={token ? "/dashboard" : "/auth"} replace />} />
        <Route path="/auth" element={<AuthPage />} />
        <Route
          path="/dashboard"
          element={
            <ProtectedRoute>
              <AppLayout>
                <DashboardPage />
              </AppLayout>
            </ProtectedRoute>
          }
        />
        <Route
          path="/quiz"
          element={
            <ProtectedRoute>
              <AppLayout>
                <QuizPage />
              </AppLayout>
            </ProtectedRoute>
          }
        />
        <Route
          path="/scores"
          element={
            <ProtectedRoute>
              <AppLayout>
                <ScoreBoardPage />
              </AppLayout>
            </ProtectedRoute>
          }
        />
        <Route
          path="/key-concepts"
          element={
            <ProtectedRoute>
              <AppLayout>
                <KeyConceptsPage />
              </AppLayout>
            </ProtectedRoute>
          }
        />
        <Route
          path="/previous-papers"
          element={
            <ProtectedRoute>
              <AppLayout>
                <PreviousPapersPage />
              </AppLayout>
            </ProtectedRoute>
          }
        />
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </AuthContext.Provider>
  );
}
