import React, { useRef, useState } from 'react';
import { UploadCloud } from 'lucide-react';

export default function DocumentUploader({ onFileSelected, isLoading }) {
  const [dragActive, setDragActive] = useState(false);
  const inputRef = useRef(null);

  const handleDrag = (e) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === "dragenter" || e.type === "dragover") {
      setDragActive(true);
    } else if (e.type === "dragleave") {
      setDragActive(false);
    }
  };

  const handleDrop = (e) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);
    
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      onFileSelected(e.dataTransfer.files[0]);
    }
  };

  const handleChange = (e) => {
    e.preventDefault();
    if (e.target.files && e.target.files[0]) {
      onFileSelected(e.target.files[0]);
    }
  };

  const onButtonClick = () => {
    inputRef.current.click();
  };

  if (isLoading) {
    return (
      <div className="loading-state">
        <UploadCloud className="spinner" />
        <h3>Processing Patient Document...</h3>
        <p>Our agents are currently analyzing, retrieving guidelines, and evaluating safety.</p>
      </div>
    );
  }

  return (
    <div 
      className={`uploader ${dragActive ? 'drag-active' : ''}`}
      onDragEnter={handleDrag}
      onDragLeave={handleDrag}
      onDragOver={handleDrag}
      onDrop={handleDrop}
      onClick={onButtonClick}
    >
      <input 
        ref={inputRef}
        type="file" 
        accept=".pdf" 
        onChange={handleChange}
        style={{ display: "none" }}
      />
      <UploadCloud className="icon" />
      <h3>Upload Patient Report</h3>
      <p>Drag and drop a PDF file here, or click to select</p>
      <button className="btn-primary" onClick={(e) => {
        e.stopPropagation();
        onButtonClick();
      }}>
        Select File
      </button>
    </div>
  );
}
