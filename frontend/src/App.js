import React, { useState } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Navbar from './components/Navbar';
import CaptionForm from './components/CaptionForm';
import History from './components/History';
import './App.css';


function App() {
  const [refreshHistory, setRefreshHistory] = useState(false);

  const handleCaptionSaved = () => {
    setRefreshHistory(!refreshHistory);
  };

  return (
    <Router>
      <Navbar />
      <div className="app-container">
        <Routes>
          <Route path="/" element={<CaptionForm onCaptionSaved={handleCaptionSaved} />} />
          <Route path="/history" element={<History key={refreshHistory} />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;
