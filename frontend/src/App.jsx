
import { useState } from "react";
import API from "./api";

function App() {
  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];

    if (!selectedFile) return;

    setFile(selectedFile);
    setPreview(URL.createObjectURL(selectedFile));
    setResult(null);
  };

  const handleUpload = async () => {
    if (!file) {
      alert("Please select an image first");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
      setLoading(true);

      const response = await API.post(
        "/upload-image",
        formData
      );

      setResult(response.data);
    } catch (error) {
      alert(
        error.response?.data?.detail ||
        "Image upload failed"
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{
      maxWidth: "800px",
      margin: "50px auto",
      padding: "30px",
      fontFamily: "Arial",
      textAlign: "center"
    }}>
      <h1>Multimodal Construction Intelligence Platform</h1>

      <h2>Construction Image Upload</h2>

      <input
        type="file"
        accept="image/jpeg,image/png,image/webp"
        onChange={handleFileChange}
      />

      {preview && (
        <div style={{ margin: "25px" }}>
          <img
            src={preview}
            alt="Construction preview"
            style={{
              maxWidth: "100%",
              maxHeight: "350px",
              borderRadius: "10px"
            }}
          />
        </div>
      )}

      <br />

      <button
        onClick={handleUpload}
        disabled={!file || loading}
        style={{
          padding: "12px 25px",
          cursor: "pointer"
        }}
      >
        {loading ? "Uploading..." : "Upload Image"}
      </button>

      {result && (
        <div style={{ marginTop: "25px" }}>
          <h3>Upload Successful!</h3>
          <p>{result.message}</p>
          <p>Filename: {result.filename}</p>
          <p>Dimensions: {result.width} × {result.height}</p>
          <p>Size: {result.size_bytes} bytes</p>
        </div>
      )}
    </div>
  );
}

export default App;
