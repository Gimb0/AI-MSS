import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Navbar from './components/Navbar';
import RegistryPage from './pages/RegistryPage';
import InferencePage from './pages/InferencePage';

function App() {
  return (
    <Router>
      <div className="app-layout">
        <Navbar />
        <main className="main-content">
          <Routes>
            <Route path="/" element={<RegistryPage />} />
            <Route path="/inference" element={<InferencePage />} />
          </Routes>
        </main>
      </div>
    </Router>
  );
}

export default App;
