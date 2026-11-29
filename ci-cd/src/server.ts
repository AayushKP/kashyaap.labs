import express, { type Request, type Response } from "express";

const app = express();
app.use(express.json());

app.get("/", (req: Request, res: Response) => {
  res.json({
    message: "Production CI/CD Pipeline",
    status: "running",
  });
});

app.get("/health", (req: Request, res: Response) => {
  res.status(200).json({
    status: "healthy",
  });
});

const PORT = process.env.PORT || 3000;

app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});
