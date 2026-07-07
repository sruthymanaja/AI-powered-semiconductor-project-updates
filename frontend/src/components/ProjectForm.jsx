import { useState, useEffect } from "react";
import { TextField, Button, Box } from "@mui/material";

const ProjectForm = ({ onSearch, value = "" }) => {
  const [project, setProject] = useState(value);

  useEffect(() => {
    setProject(value);
  }, [value]);

  const handleSubmit = () => {
    if (!project) return;
    onSearch(project);
  };

  return (
    <Box display="flex" gap={2} alignItems="center" className="input-wrapper">
      <TextField
        label="Project Name"
        size="small"
        value={project}
        onChange={(e) => setProject(e.target.value)}
      fullWidth
      />
      <Button variant="contained" onClick={handleSubmit}>
        Analyze
      </Button>
    </Box>
  );
};

export default ProjectForm;
