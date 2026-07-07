import { CircularProgress, Box } from "@mui/material";

const Loader = () => {
  return (
    <Box display="flex" justifyContent="center" marginTop={4}>
      <CircularProgress />
    </Box>
  );
};

export default Loader;