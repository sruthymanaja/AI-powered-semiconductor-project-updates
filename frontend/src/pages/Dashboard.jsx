import { useState } from "react";
import { Button, Box, Alert } from "@mui/material";
import { DataGrid } from "@mui/x-data-grid";
import ProjectForm from "../components/ProjectForm";
import ResultCard from "../components/ResultCard";
import Loader from "../components/Loader";
import { analyzeProject, getLatestProjects } from "../api/agent";

const Dashboard = () => {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [projects, setProjects] = useState([]);
  const [searchValue, setSearchValue] = useState("");

  const handleSearch = async (projectName) => {
    try {
      setLoading(true);
      setError(null);
      setData(null);
      const response = await analyzeProject(projectName);
      setData(response.data);
    } catch (err) {
      setError(err.response?.data?.message || err.message || "Something went wrong");
    } finally {
      setLoading(false);
    }
  };

  const handleGetLatest = async () => {
    try {
      setLoading(true);
      setError(null);
      const response = await getLatestProjects();
      setProjects(response.data || []);
    } catch (err) {
      setError(err.response?.data?.message || err.message || "Failed to fetch projects");
    }
    finally {
      setLoading(false);
    }
  };

  const handleViewDetails = (projectName) => {
    setSearchValue(projectName);
    handleSearch(projectName);
  };

  const columns = [
    { field: "project_name", headerName: "Project Name", flex: 1 },
    { field: "current_status", headerName: "Current Status", flex: 1 },
    { field: "timeline", headerName: "Timeline", flex: 0.8 },
    { field: "epc_contractor", headerName: "EPC / Contractor", flex: 1 },
    { field: "last_updated", headerName: "Last Updated", flex: 0.8 },
    {
      field: "actions",
      headerName: "Actions",
      flex: 0.7,
      sortable: false,
      renderCell: (params) => (
        <Button size="small" variant="outlined" onClick={() => handleViewDetails(params.row.project_name)}>
          View Details
        </Button>
      ),
    },
  ];

  return (
    <div style={{ padding: "30px" }}>
      <h1>Semiconductor AI Agent</h1>

      {/* Toolbar */}
      <Box display="flex" justifyContent="space-between" alignItems="center" mb={3} className="wrapper">
       {/* <div>
         <Button variant="contained" color="primary" onClick={handleGetLatest}>
          Get Latest Project Status
        </Button>
       </div> */}
        <ProjectForm onSearch={handleSearch} value={searchValue} />
      </Box>

      {/* Dashboard Table */}
      {projects.length > 0 && (
        <Box sx={{ height: 400, mb: 3 }}>
          <DataGrid
            rows={projects}
            columns={columns}
            pageSize={5}
            rowsPerPageOptions={[5]}
            disableRowSelectionOnClick
              getRowHeight={() => "auto"}
  sx={{
    "& .MuiDataGrid-cell": {
      whiteSpace: "normal",
      lineHeight: "1.5",
      alignItems: "flex-start",
      py: 1,
    },
  }}
          />
        </Box>
      )}

      {loading && <Loader />}
      {error && <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>}
      <ResultCard data={data} />
    </div>
  );
};

export default Dashboard;
