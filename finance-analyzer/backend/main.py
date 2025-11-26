from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from services.parallax_client import ParallaxClient
from services.finance_analyzer import FinanceAnalyzer
import uvicorn

app = FastAPI(
    title="家庭财务分析 API",
    description="基于 Parallax 本地 AI 的家庭财务智能分析系统",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

parallax_client = ParallaxClient()
analyzer = FinanceAnalyzer(parallax_client)

class Transaction(BaseModel):
    date: str
    category: str
    amount: float
    description: str
    type: str  # income or expense

class AnalysisRequest(BaseModel):
    transactions: List[Transaction]
    period: Optional[str] = "month"

@app.get("/")
def root():
    return {
        "message": "家庭财务分析 API",
        "version": "1.0.0"
    }

@app.post("/api/analyze")
async def analyze_finances(request: AnalysisRequest):
    """分析财务数据"""
    try:
        analysis = analyzer.analyze(request.transactions, request.period)
        return {
            "success": True,
            "analysis": analysis
        }
    except Exception as e:
        raise HTTPException(500, f"分析失败: {str(e)}")

@app.post("/api/categorize")
async def categorize_transaction(transaction: Transaction):
    """智能分类交易"""
    try:
        category = analyzer.categorize(transaction.description, transaction.amount)
        return {
            "success": True,
            "category": category
        }
    except Exception as e:
        raise HTTPException(500, f"分类失败: {str(e)}")

@app.post("/api/predict")
async def predict_finances(request: AnalysisRequest):
    """预测未来财务状况"""
    try:
        prediction = analyzer.predict(request.transactions, request.period)
        return {
            "success": True,
            "prediction": prediction
        }
    except Exception as e:
        raise HTTPException(500, f"预测失败: {str(e)}")

@app.get("/api/parallax-status")
def check_parallax():
    """检查 Parallax 连接状态"""
    is_connected = parallax_client.is_connected()
    return {
        "connected": is_connected,
        "model": parallax_client.model,
        "endpoint": parallax_client.base_url
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)

