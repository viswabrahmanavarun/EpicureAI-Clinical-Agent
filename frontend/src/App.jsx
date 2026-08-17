import React, { useState } from 'react';
import { Stethoscope } from 'lucide-react';
import DocumentUploader from './components/DocumentUploader';
import ReportView from './components/ReportView';

function App() {
  const [loading, setLoading] = useState(false);
  const [report, setReport] = useState(null);
  const [error, setError] = useState(null);

  const handleFileUpload = async (file) => {
    setLoading(true);
    setError(null);
    setReport(null);

    const formData = new FormData();
    formData.append('file', file);

    try {
      const apiUrl = import.meta.env.VITE_API_URL || '';
      const response = await fetch(`${apiUrl}/api/process-document`, {
        method: 'POST',
        body: formData,
      });

      if (!response.ok) {
        throw new Error(`Server returned ${response.status} ${response.statusText}`);
      }

      const data = await response.json();
      setReport(data);
    } catch (err) {
      console.error(err);
      setError(err.message || "Failed to process document");
    } finally {
      setLoading(false);
    }
  };

  const reset = () => {
    setReport(null);
    setError(null);
  };

  return (
    <div className="container">
      <header className="app-header">
        <Stethoscope size={28} className="icon" />
        <h1>EpicureAI Clinical Support</h1>
      </header>

      <main>
        {error && (
          <div className="safety-alert unsafe">
            <h3>Error Processing Document</h3>
            <p>{error}</p>
            <button className="btn-primary" style={{marginTop: '1rem'}} onClick={reset}>Try Again</button>
          </div>
        )}

        {!report && !error && (
          <DocumentUploader onFileSelected={handleFileUpload} isLoading={loading} />
        )}

        {report && (
          <ReportView data={report} onReset={reset} />
        )}
      </main>
    </div>
  );
}

export default App;
