
import axios from "axios";

const API = axios.create({
  baseURL: "https://constructiq-backend-aput.onrender.com",
});

export default API;
