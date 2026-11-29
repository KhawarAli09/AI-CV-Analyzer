
import { useRef, useState } from "react";
import { Link } from "react-router-dom";

function UploadCV() {
  const [selectedFile, setSelectedFile] = useState(null);
  const [error, setError] = useState("");

  const fileInput = useRef(null);

  function handleFileChange(event) {
    const file = event.target.files[0];

    if (!file) {
      return;
    }

    const fileName = file.name.toLowerCase();

    // Check file format
    if (!fileName.endsWith(".pdf") && !fileName.endsWith(".docx")) {
      setError("Only PDF and DOCX files are allowed.");
      setSelectedFile(null);
      event.target.value = "";
      return;
    }

    // Check file size (5 MB)
    if (file.size > 5 * 1024 * 1024) {
      setError("File size must not exceed 5 MB.");
      setSelectedFile(null);
      event.target.value = "";
      return;
    }

    setSelectedFile(file);
    setError("");
  }

  function removeFile() {
    setSelectedFile(null);
    setError("");
    fileInput.current.value = "";
  }

  return (
    <div className="upload-page">

      <header className="upload-header">
        <div>
          <h1>Upload Your CV</h1>
          <p>Upload your resume to get an AI-powered analysis.</p>
        </div>

        <Link to="/" className="back-button">
          Back to Dashboard
        </Link>
      </header>

      <div className="upload-container">

        <div className="upload-icon">↑</div>

        <h2>Upload Your Resume</h2>

        <p>
          Select your CV in PDF or DOCX format.
        </p>

        <label className="file-label">
          Choose File

          <input
            ref={fileInput}
            type="file"
            accept=".pdf,.docx"
            onChange={handleFileChange}
          />
        </label>

        {error && (
          <p className="error-message">{error}</p>
        )}

        {selectedFile && (
          <div className="selected-file">

            <div>
              <strong>{selectedFile.name}</strong>
              <p>
                {(selectedFile.size / (1024 * 1024)).toFixed(2)} MB
              </p>
            </div>

            <button
              className="remove-button"
              onClick={removeFile}
            >
              Remove
            </button>

          </div>
        )}

        <p className="file-info">
          Supported formats: PDF and DOCX | Maximum size: 5 MB
        </p>

      </div>
    </div>
  );
}

export default UploadCV;
