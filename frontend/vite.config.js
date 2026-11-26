import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  server: {
    host: "0.0.0.0",
    port: 43123,
    strictPort: true,
    proxy: {
      "/api": {
        target: process.env.API_PROXY || "http://127.0.0.1:8741",
        changeOrigin: true,
      },
    },
  },
});
