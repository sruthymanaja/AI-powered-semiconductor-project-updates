import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:8000",
});

export const analyzeProject = async (projectName) => {
  const response = await API.post("/project/analyze", {
    project_name: projectName,
  });
  return response.data;
};

export const getLatestProjects = async () => {
  const response = await API.get("/projects/latest");
  return response.data;
};