from typing import List, Dict, Any
from services.parallax_client import ParallaxClient
from datetime import datetime
import json

class FinanceAnalyzer:
    """财务分析器"""
    
    def __init__(self, llm_client: ParallaxClient):
        self.llm_client = llm_client
    
    def analyze(self, transactions: List[Dict], period: str = "month") -> Dict[str, Any]:
        """分析财务数据"""
        # 计算基础统计
        total_income = sum(t['amount'] for t in transactions if t['type'] == 'income')
        total_expense = sum(t['amount'] for t in transactions if t['type'] == 'expense')
        balance = total_income - total_expense
        
        # 按类别统计支出
        expense_by_category = {}
        for t in transactions:
            if t['type'] == 'expense':
                category = t['category']
                expense_by_category[category] = expense_by_category.get(category, 0) + t['amount']
        
        # 构建提示词
        prompt = f"""作为财务分析专家，请分析以下家庭财务数据并给出专业建议。

财务数据：
- 总收入：{total_income} 元
- 总支出：{total_expense} 元
- 结余：{balance} 元
- 支出分类：{json.dumps(expense_by_category, ensure_ascii=False)}

请以JSON格式回复（不要包含其他文字）：
{{
  "summary": "总体评价（50字内）",
  "insights": [
    "洞察1",
    "洞察2"
  ],
  "recommendations": [
    "建议1",
    "建议2"
  ],
  "warnings": [
    "警告1（如有）"
  ],
  "savings_rate": {balance / total_income * 100 if total_income > 0 else 0}
}}

请确保JSON格式正确。"""
        
        # 调用 AI
        ai_response = self.llm_client.generate(prompt)
        
        # 解析响应
        try:
            json_match = ai_response.match(/\{[\s\S]*\}/)
            if json_match:
                ai_analysis = json.loads(json_match[0])
            else:
                ai_analysis = {}
        except:
            ai_analysis = {}
        
        return {
            "total_income": total_income,
            "total_expense": total_expense,
            "balance": balance,
            "expense_by_category": expense_by_category,
            "ai_analysis": ai_analysis
        }
    
    def categorize(self, description: str, amount: float) -> str:
        """智能分类交易"""
        prompt = f"""请将以下交易分类到以下类别之一：
餐饮、交通、购物、娱乐、医疗、教育、住房、其他

交易描述：{description}
金额：{amount} 元

只返回类别名称，不要其他文字。"""
        
        category = self.llm_client.generate(prompt, max_tokens=50)
        return category.strip()
    
    def predict(self, transactions: List[Dict], period: str = "month") -> Dict[str, Any]:
        """预测未来财务状况"""
        # 计算平均收入和支出
        incomes = [t['amount'] for t in transactions if t['type'] == 'income']
        expenses = [t['amount'] for t in transactions if t['type'] == 'expense']
        
        avg_income = sum(incomes) / len(incomes) if incomes else 0
        avg_expense = sum(expenses) / len(expenses) if expenses else 0
        
        prompt = f"""基于以下历史财务数据，预测未来{period}的财务状况。

历史数据：
- 平均月收入：{avg_income} 元
- 平均月支出：{avg_expense} 元
- 交易记录数：{len(transactions)}

请以JSON格式回复：
{{
  "predicted_income": 预测收入,
  "predicted_expense": 预测支出,
  "predicted_balance": 预测结余,
  "trend": "上升/下降/稳定",
  "confidence": "高/中/低"
}}

只返回JSON，不要其他文字。"""
        
        ai_response = self.llm_client.generate(prompt)
        
        try:
            json_match = ai_response.match(/\{[\s\S]*\}/)
            if json_match:
                prediction = json.loads(json_match[0])
            else:
                prediction = {}
        except:
            prediction = {}
        
        return prediction

