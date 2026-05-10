import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:8000",
});

export const analyzeHistory = async (topic) => {
  const response = await API.post("/analyze", {
    topic: topic,
  });

  return response.data;
};