
import { useEffect, useState } from "react";
import { BrowserRouter, Routes, Route } from "react-router-dom";

import Dashboard from "./components/Dashboard";
import UploadCV from "./pages/UploadCV";
import { checkBackend } from "./services/api";

import "./App.css";

function App() {
  const [backendStatus, setBackendStatus] = useState("Checking...");

  useEffect(() => {
    async function testConnection() {
      try {
        const data = await checkBackend();
        setBackendStatus(data.status);
      } catch (error) {
        setBackendStatus("Disconnected");
      }
    }

    testConnection();
  }, []);

  return (
    <BrowserRouter>

      <div style={{ padding: "8px 20px", background: "#151e30" }}>
        Backend Status: {backendStatus}
      </div>

      <Routes>
        <Route path="/" element={<Dashboard />} />
        <Route path="/upload" element={<UploadCV />} />
      </Routes>

    </BrowserRouter>
  );
}

export default App;
