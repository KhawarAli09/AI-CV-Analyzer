
import { Link } from "react-router-dom";

function Dashboard() {
  return (
    <div className="dashboard">

      {/* Sidebar */}
      <aside className="sidebar">
        <h2 className="logo">AI CV Analyzer</h2>

        <p className="menu-title">MAIN MENU</p>

        <nav>
          <a className="nav-link active" href="#">Dashboard</a>
          <Link className="nav-link" to="/upload">Upload CV</Link>
          <a className="nav-link" href="#">CV Analysis</a>
          <a className="nav-link" href="#">Recommended Jobs</a>
          <a className="nav-link" href="#">Job Matching</a>
          <a className="nav-link" href="#">History</a>
        </nav>

        <div className="sidebar-bottom">
          <a className="nav-link" href="#">Settings</a>
          <a className="nav-link" href="#">Logout</a>
        </div>
      </aside>

      {/* Main Content */}
      <main className="main-content">

        <header className="topbar">
          <div>
            <h1>Dashboard</h1>
            <p>Welcome back! Here's your CV overview.</p>
          </div>

          <div className="profile">
            <span>KA</span>
            <div>
              <strong>Khawar Ali</strong>
              <p>Student Account</p>
            </div>
          </div>
        </header>

        {/* Statistics */}
        <section className="stats-grid">

          <div className="stat-card">
            <p>Total CVs</p>
            <h2>04</h2>
            <span>Uploaded resumes</span>
          </div>

          <div className="stat-card">
            <p>Average CV Score</p>
            <h2>78/100</h2>
            <span>Your average score</span>
          </div>

          <div className="stat-card">
            <p>Jobs Matched</p>
            <h2>12</h2>
            <span>Potential opportunities</span>
          </div>

          <div className="stat-card">
            <p>Analyses</p>
            <h2>08</h2>
            <span>Completed analyses</span>
          </div>

        </section>

        {/* Upload Section */}
        <section className="upload-card">
          <div>
            <h2>Analyze Your CV</h2>
            <p>
              Upload your resume and discover your strengths,
              weaknesses and suitable job opportunities.
            </p>
          </div>

        <Link className="upload-button" to="/upload">
             + Upload New CV
        </Link>
        </section>

        {/* Bottom Sections */}
        <section className="content-grid">

          <div className="content-card">
            <h2>Recent CV Analysis</h2>

            <div className="analysis-item">
              <div>
                <strong>My_Resume.pdf</strong>
                <p>November 27, 2026</p>
              </div>
              <span className="score">82/100</span>
            </div>

            <div className="analysis-item">
              <div>
                <strong>Updated_CV.pdf</strong>
                <p>November 24, 2026</p>
              </div>
              <span className="score">75/100</span>
            </div>
          </div>

          <div className="content-card">
            <h2>Recommended Job Roles</h2>

            <div className="job-item">
              <strong>Python Developer</strong>
              <span>85% Match</span>
            </div>

            <div className="job-item">
              <strong>Backend Developer</strong>
              <span>78% Match</span>
            </div>

            <div className="job-item">
              <strong>Data Analyst</strong>
              <span>72% Match</span>
            </div>
          </div>

        </section>

      </main>
    </div>
  );
}

export default Dashboard;
