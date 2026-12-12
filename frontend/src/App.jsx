
import { useState } from "react";
import API from "./api";
import "./App.css";

const features = [
  { id: "overview", name: "Overview", icon: "⌂" },
  { id: "upload", name: "Image Upload", icon: "▧" },
  { id: "safety", name: "Safety Assessment", icon: "⚠" },
  { id: "crack", name: "Crack Assessment", icon: "⌁" },
  { id: "valuation", name: "Property Valuation", icon: "₹" },
  { id: "planning", name: "Project Planning", icon: "▤" },
  { id: "daily", name: "Daily Site Assistant", icon: "✓" },
  { id: "chat", name: "Construction Chatbot", icon: "✉" },
  { id: "weather", name: "Weather Advisory", icon: "☀" },
];

const forms = {
  safety: {
    title: "Construction Safety Assessment",
    description: "Describe the construction site conditions and possible hazards.",
    endpoint: "/analyze-safety",
    fields: [
      { name: "description", label: "Site Description", type: "textarea", placeholder: "Example: Workers are working without helmets near an open edge." },
    ],
  },
  crack: {
    title: "Structural Crack Assessment",
    description: "Enter the visible crack characteristics for a preliminary assessment.",
    endpoint: "/analyze-crack",
    fields: [
      { name: "description", label: "Crack Description", type: "textarea", placeholder: "Example: A wide and deep crack is visible on the concrete wall." },
    ],
  },
  valuation: {
    title: "Real Estate Valuation",
    description: "Enter property details to calculate a preliminary estimated value.",
    endpoint: "/calculate-valuation",
    fields: [
      { name: "location", label: "Property Location", placeholder: "Pune, Maharashtra" },
      { name: "property_type", label: "Property Type", placeholder: "Residential" },
      { name: "area_sqft", label: "Area (sq. ft.)", type: "number" },
      { name: "price_per_sqft", label: "Price per sq. ft. (₹)", type: "number" },
      { name: "property_age", label: "Property Age (years)", type: "number" },
    ],
  },
  planning: {
    title: "Construction Project Planning",
    description: "Estimate preliminary materials, costs and project duration.",
    endpoint: "/generate-project-plan",
    fields: [
      { name: "area_sqft", label: "Area per Floor (sq. ft.)", type: "number" },
      { name: "floors", label: "Number of Floors", type: "number" },
      { name: "construction_type", label: "Construction Type", placeholder: "Residential" },
      { name: "budget", label: "Total Budget (₹)", type: "number" },
    ],
  },
  daily: {
    title: "Daily Construction Site Assistant",
    description: "Generate a preliminary daily work plan and site checklist.",
    endpoint: "/generate-daily-plan",
    fields: [
      { name: "project_name", label: "Project Name", placeholder: "Residential Building Project" },
      { name: "work_type", label: "Work Type", placeholder: "Concrete casting" },
      { name: "number_of_workers", label: "Number of Workers", type: "number" },
      { name: "work_hours", label: "Working Hours", type: "number" },
      { name: "weather_condition", label: "Weather Condition", placeholder: "Clear / Rain / Extreme heat" },
    ],
  },
  chat: {
    title: "Construction Knowledge Assistant",
    description: "Ask questions about construction materials, safety, foundations and planning.",
    endpoint: "/chat",
    fields: [
      { name: "question", label: "Your Question", type: "textarea", placeholder: "What is concrete and how should it be cured?" },
    ],
  },
  weather: {
    title: "Weather-Based Site Advisory",
    description: "Check forecast conditions and preliminary construction weather risks.",
    endpoint: "/weather-advisory",
    fields: [
      { name: "location", label: "City or Location", placeholder: "Pune, Maharashtra" },
      { name: "work_type", label: "Construction Activity", placeholder: "Concrete casting" },
    ],
  },
};

function ResultValue({ value }) {
  if (Array.isArray(value)) {
    return (
      <ul className="result-list">
        {value.map((item, index) => (
          <li key={index}>{typeof item === "object" ? JSON.stringify(item) : String(item)}</li>
        ))}
      </ul>
    );
  }

  if (value && typeof value === "object") {
    return (
      <div className="nested-result">
        {Object.entries(value).map(([key, item]) => (
          <div className="result-row" key={key}>
            <span className="result-key">{key.replaceAll("_", " ")}</span>
            <div className="result-value"><ResultValue value={item} /></div>
          </div>
        ))}
      </div>
    );
  }

  return <span>{String(value ?? "—")}</span>;
}

function App() {
  const [activePage, setActivePage] = useState("overview");
  const [formValues, setFormValues] = useState({});
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState(null);

  const changePage = (page) => {
    setActivePage(page);
    setFormValues({});
    setResult(null);
    setError("");
  };

  const handleInputChange = (event) => {
    const { name, value } = event.target;
    setFormValues((previous) => ({
      ...previous,
      [name]: value,
    }));
  };

  const handleFeatureSubmit = async (event) => {
    event.preventDefault();
    const config = forms[activePage];

    if (!config) return;

    setLoading(true);
    setError("");
    setResult(null);

    const payload = { ...formValues };

    config.fields.forEach((field) => {
      if (field.type === "number") {
        payload[field.name] = Number(payload[field.name]);
      }
    });

    try {
      const response = await API.post(config.endpoint, payload);
      setResult(response.data);
    } catch (err) {
      setError(
        err.response?.data?.detail ||
        "Unable to process your request. Please check the backend server."
      );
    } finally {
      setLoading(false);
    }
  };

  const handleFileChange = (event) => {
    const selectedFile = event.target.files?.[0];

    if (!selectedFile) return;

    setFile(selectedFile);
    setPreview(URL.createObjectURL(selectedFile));
    setResult(null);
    setError("");
  };

  const handleUpload = async () => {
    if (!file) {
      setError("Please select an image first.");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    setLoading(true);
    setError("");
    setResult(null);

    try {
      const response = await API.post("/upload-image", formData);
      setResult(response.data);
    } catch (err) {
      setError(
        err.response?.data?.detail || "Image upload failed."
      );
    } finally {
      setLoading(false);
    }
  };

  const currentFeature = features.find((item) => item.id === activePage);

  return (
    <div className="app-layout">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-logo">CI</div>
          <div>
            <h2>ConstructIQ</h2>
            <span>Intelligence Platform</span>
          </div>
        </div>

        <div className="sidebar-label">WORKSPACE</div>

        <nav className="navigation">
          {features.map((feature) => (
            <button
              key={feature.id}
              className={`nav-item ${activePage === feature.id ? "active" : ""}`}
              onClick={() => changePage(feature.id)}
            >
              <span className="nav-icon">{feature.icon}</span>
              <span>{feature.name}</span>
            </button>
          ))}
        </nav>

        <div className="sidebar-footer">
          <span className="status-dot"></span>
          Backend connected through API
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div>
            <span className="breadcrumb">Workspace / </span>
            <strong>{currentFeature?.name}</strong>
          </div>
          <div className="topbar-status">
            <span className="status-dot"></span>
            Construction Intelligence
          </div>
        </header>

        <div className="page-content">
          {activePage === "overview" && (
            <>
              <section className="welcome-section">
                <div>
                  <span className="eyebrow">CONSTRUCTION MANAGEMENT PLATFORM</span>
                  <h1>Construction Intelligence Dashboard</h1>
                  <p>
                    Manage construction information, generate preliminary
                    assessments and access project support tools.
                  </p>
                </div>
              </section>

              <section className="overview-heading">
                <h2>Platform Modules</h2>
                <p>Select a module to get started.</p>
              </section>

              <section className="feature-grid">
                {features.filter((item) => item.id !== "overview").map((item) => (
                  <button
                    className="feature-card"
                    key={item.id}
                    onClick={() => changePage(item.id)}
                  >
                    <span className="feature-icon">{item.icon}</span>
                    <h3>{item.name}</h3>
                    <p>Open module and submit project information.</p>
                    <span className="feature-link">Open module →</span>
                  </button>
                ))}
              </section>
            </>
          )}

          {activePage === "upload" && (
            <section className="module-panel">
              <div className="module-heading">
                <span className="eyebrow">IMAGE MANAGEMENT</span>
                <h1>Construction Image Upload</h1>
                <p>Select a construction site image and upload it to the backend.</p>
              </div>

              <div className="upload-area">
                <div className="upload-symbol">↑</div>
                <h3>Select a construction image</h3>
                <p>Supported formats: JPG, PNG and WEBP. Maximum size: 10 MB.</p>
                <input
                  type="file"
                  accept="image/jpeg,image/png,image/webp"
                  onChange={handleFileChange}
                />
              </div>

              {preview && (
                <div className="preview-panel">
                  <h3>Image Preview</h3>
                  <img src={preview} alt="Construction site preview" />
                  <p>{file?.name}</p>
                </div>
              )}

              <button
                className="primary-button"
                onClick={handleUpload}
                disabled={!file || loading}
              >
                {loading ? "Uploading..." : "Upload Image"}
              </button>
            </section>
          )}

          {forms[activePage] && (
            <section className="module-panel">
              <div className="module-heading">
                <span className="eyebrow">PROJECT INTELLIGENCE TOOL</span>
                <h1>{forms[activePage].title}</h1>
                <p>{forms[activePage].description}</p>
              </div>

              <form className="feature-form" onSubmit={handleFeatureSubmit}>
                {forms[activePage].fields.map((field) => (
                  <div className="form-group" key={field.name}>
                    <label htmlFor={field.name}>{field.label}</label>

                    {field.type === "textarea" ? (
                      <textarea
                        id={field.name}
                        name={field.name}
                        value={formValues[field.name] || ""}
                        onChange={handleInputChange}
                        placeholder={field.placeholder}
                        required
                        rows={5}
                      />
                    ) : (
                      <input
                        id={field.name}
                        name={field.name}
                        type={field.type || "text"}
                        min={field.type === "number" ? 0 : undefined}
                        step={field.type === "number" ? "any" : undefined}
                        value={formValues[field.name] || ""}
                        onChange={handleInputChange}
                        placeholder={field.placeholder || ""}
                        required
                      />
                    )}
                  </div>
                ))}

                <button
                  type="submit"
                  className="primary-button"
                  disabled={loading}
                >
                  {loading ? "Processing..." : "Generate Assessment"}
                </button>
              </form>
            </section>
          )}

          {error && (
            <div className="error-message">
              <strong>Request failed</strong>
              <p>{error}</p>
            </div>
          )}

          {result && (
            <section className="result-panel">
              <div className="result-heading">
                <div>
                  <span className="eyebrow">BACKEND RESPONSE</span>
                  <h2>Result and Assessment</h2>
                </div>
                <span className="result-status">
                  {result.status || "Completed"}
                </span>
              </div>

              <div className="result-content">
                {Object.entries(result).map(([key, value]) => (
                  <div className="result-row" key={key}>
                    <span className="result-key">
                      {key.replaceAll("_", " ")}
                    </span>
                    <div className="result-value">
                      <ResultValue value={value} />
                    </div>
                  </div>
                ))}
              </div>
            </section>
          )}

          <footer className="page-footer">
            Multimodal Construction Intelligence Platform
            <span>Preliminary outputs require professional verification.</span>
          </footer>
        </div>
      </main>
    </div>
  );
}

export default App;
