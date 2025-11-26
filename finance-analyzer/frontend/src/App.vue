<template>
  <div class="app">
    <header class="header">
      <h1>💰 家庭财务智能分析系统</h1>
      <p class="subtitle">基于 Parallax 本地 AI，保护财务隐私</p>
    </header>

    <main class="main-content">
      <div class="container">
        <!-- 交易输入 -->
        <section class="section">
          <h2>📝 添加交易</h2>
          <div class="transaction-form">
            <input v-model="newTransaction.date" type="date" placeholder="日期" />
            <input v-model="newTransaction.description" type="text" placeholder="描述" />
            <input v-model.number="newTransaction.amount" type="number" placeholder="金额" step="0.01" />
            <select v-model="newTransaction.type">
              <option value="income">收入</option>
              <option value="expense">支出</option>
            </select>
            <button @click="addTransaction" class="btn btn-primary">添加</button>
          </div>
        </section>

        <!-- 交易列表 -->
        <section class="section">
          <h2>📋 交易记录</h2>
          <div class="transaction-list">
            <div v-for="(tx, index) in transactions" :key="index" class="transaction-item">
              <span class="date">{{ tx.date }}</span>
              <span class="description">{{ tx.description }}</span>
              <span :class="['amount', tx.type]">
                {{ tx.type === 'income' ? '+' : '-' }}{{ tx.amount.toFixed(2) }}
              </span>
              <span class="category">{{ tx.category || '未分类' }}</span>
              <button @click="removeTransaction(index)" class="btn-small">删除</button>
            </div>
          </div>
        </section>

        <!-- 分析按钮 -->
        <section class="section">
          <button @click="analyze" class="btn btn-large" :disabled="loading">
            {{ loading ? '分析中...' : '🤖 AI 分析财务' }}
          </button>
        </section>

        <!-- 分析结果 -->
        <section v-if="analysis" class="section">
          <h2>📊 分析结果</h2>
          
          <!-- 统计卡片 -->
          <div class="stats-grid">
            <div class="stat-card">
              <h3>总收入</h3>
              <p class="stat-value income">¥{{ analysis.total_income.toFixed(2) }}</p>
            </div>
            <div class="stat-card">
              <h3>总支出</h3>
              <p class="stat-value expense">¥{{ analysis.total_expense.toFixed(2) }}</p>
            </div>
            <div class="stat-card">
              <h3>结余</h3>
              <p class="stat-value" :class="analysis.balance >= 0 ? 'income' : 'expense'">
                ¥{{ analysis.balance.toFixed(2) }}
              </p>
            </div>
          </div>

          <!-- 图表 -->
          <div class="chart-container">
            <v-chart :option="chartOption" style="height: 400px;" />
          </div>

          <!-- AI 分析 -->
          <div v-if="analysis.ai_analysis" class="ai-analysis">
            <h3>🤖 AI 分析</h3>
            <div class="analysis-content">
              <p><strong>总体评价：</strong>{{ analysis.ai_analysis.summary }}</p>
              
              <div v-if="analysis.ai_analysis.insights" class="insights">
                <h4>洞察：</h4>
                <ul>
                  <li v-for="(insight, i) in analysis.ai_analysis.insights" :key="i">{{ insight }}</li>
                </ul>
              </div>
              
              <div v-if="analysis.ai_analysis.recommendations" class="recommendations">
                <h4>建议：</h4>
                <ul>
                  <li v-for="(rec, i) in analysis.ai_analysis.recommendations" :key="i">{{ rec }}</li>
                </ul>
              </div>
            </div>
          </div>
        </section>
      </div>
    </main>
  </div>
</template>

<script>
import { ref, computed } from 'vue';
import axios from 'axios';
import { use } from 'echarts/core';
import { CanvasRenderer } from 'echarts/renderers';
import { PieChart, BarChart } from 'echarts/charts';
import {
  TitleComponent,
  TooltipComponent,
  LegendComponent,
} from 'echarts/components';
import VChart from 'vue-echarts';

use([
  CanvasRenderer,
  PieChart,
  BarChart,
  TitleComponent,
  TooltipComponent,
  LegendComponent,
]);

const API_BASE = 'http://localhost:8000/api';

export default {
  name: 'App',
  components: {
    VChart,
  },
  setup() {
    const transactions = ref([]);
    const analysis = ref(null);
    const loading = ref(false);
    
    const newTransaction = ref({
      date: new Date().toISOString().split('T')[0],
      description: '',
      amount: 0,
      type: 'expense',
      category: '',
    });

    const addTransaction = () => {
      if (newTransaction.value.description && newTransaction.value.amount) {
        transactions.value.push({ ...newTransaction.value });
        newTransaction.value = {
          date: new Date().toISOString().split('T')[0],
          description: '',
          amount: 0,
          type: 'expense',
          category: '',
        };
      }
    };

    const removeTransaction = (index) => {
      transactions.value.splice(index, 1);
    };

    const analyze = async () => {
      if (transactions.value.length === 0) {
        alert('请先添加交易记录');
        return;
      }

      loading.value = true;
      try {
        const response = await axios.post(`${API_BASE}/analyze`, {
          transactions: transactions.value,
          period: 'month',
        });
        
        analysis.value = response.data.analysis;
      } catch (error) {
        alert('分析失败: ' + (error.response?.data?.detail || error.message));
      } finally {
        loading.value = false;
      }
    };

    const chartOption = computed(() => {
      if (!analysis.value) return null;

      const categories = Object.keys(analysis.value.expense_by_category);
      const values = Object.values(analysis.value.expense_by_category);

      return {
        title: {
          text: '支出分类',
          left: 'center',
        },
        tooltip: {
          trigger: 'item',
          formatter: '{b}: ¥{c} ({d}%)',
        },
        series: [
          {
            type: 'pie',
            radius: '60%',
            data: categories.map((cat, i) => ({
              value: values[i],
              name: cat,
            })),
            emphasis: {
              itemStyle: {
                shadowBlur: 10,
                shadowOffsetX: 0,
                shadowColor: 'rgba(0, 0, 0, 0.5)',
              },
            },
          },
        ],
      };
    });

    return {
      transactions,
      analysis,
      loading,
      newTransaction,
      addTransaction,
      removeTransaction,
      analyze,
      chartOption,
    };
  },
};
</script>

