<template>
  <div class="alert-container">
    <el-container class="alert-layout">
      <!-- 查询条件区域 -->
      <el-header class="filter-header">
        <el-card class="filter-card" shadow="never">
          <template #header>
            <div class="filter-header-title">
              <i class="el-icon-warning"></i>
              <span>告警查询条件</span>
            </div>
          </template>
          <el-form :inline="true" :model="searchForm" class="alert-filter-form">
            <el-row :gutter="16">
              <el-col :span="6">
                <el-form-item label="告警ID">
                  <el-input 
                    v-model="searchForm.alarmId" 
                    placeholder="请输入告警ID" 
                    clearable
                    class="full-width-input">
                  </el-input>
                </el-form-item>
              </el-col>
              <el-col :span="6">
                <el-form-item label="告警类型">
                  <el-input 
                    v-model="searchForm.alarmType" 
                    placeholder="请输入告警类型" 
                    clearable
                    class="full-width-input">
                  </el-input>
                </el-form-item>
              </el-col>
              <el-col :span="6">
                <el-form-item label="告警等级">
                  <el-input 
                    v-model="searchForm.alarmLevel" 
                    placeholder="请输入告警等级" 
                    clearable
                    class="full-width-input">
                  </el-input>
                </el-form-item>
              </el-col>
              <el-col :span="6">
                <el-form-item label="告警状态">
                  <el-input 
                    v-model="searchForm.alarmStatus" 
                    placeholder="请输入告警状态" 
                    clearable
                    class="full-width-input">
                  </el-input>
                </el-form-item>
              </el-col>
            </el-row>
            <el-row :gutter="16" style="margin-top: 12px;">
              <el-col :span="6">
                <el-form-item label="告警内容">
                  <el-input 
                    v-model="searchForm.alarmContent" 
                    placeholder="请输入告警内容" 
                    clearable
                    class="full-width-input">
                  </el-input>
                </el-form-item>
              </el-col>
              <el-col :span="6">
                <el-form-item label="设备ID">
                  <el-input 
                    v-model="searchForm.deviceId" 
                    placeholder="请输入设备ID" 
                    clearable
                    class="full-width-input">
                  </el-input>
                </el-form-item>
              </el-col>
              <el-col :span="6">
                <el-form-item label="解除操作员">
                  <el-input 
                    v-model="searchForm.releaseOperator" 
                    placeholder="请输入解除操作员" 
                    clearable
                    class="full-width-input">
                  </el-input>
                </el-form-item>
              </el-col>
              <el-col :span="6">
                <el-form-item label="时间范围">
                  <el-date-picker
                    v-model="value2"
                    type="datetimerange"
                    align="right"
                    start-placeholder="开始日期"
                    end-placeholder="结束日期"
                    :default-time="['12:00:00', '08:00:00']"
                    class="full-width-input"
                    format="yyyy-MM-dd HH:mm:ss"
                    value-format="yyyy-MM-dd HH:mm:ss">
                  </el-date-picker>
                </el-form-item>
              </el-col>
            </el-row>
            <el-row style="margin-top: 16px;">
              <el-col :span="24" style="text-align: right;">
                <el-button type="primary" icon="el-icon-search" @click="search">查询</el-button>
                <el-button icon="el-icon-refresh" @click="resetFilters">重置</el-button>
              </el-col>
            </el-row>
          </el-form>
        </el-card>
      </el-header>

      <!-- 内容区域 -->
      <el-main class="content-main">
        <el-card class="table-card" shadow="hover">
          <template #header>
            <div class="table-header">
              <div class="table-title">
                <i class="el-icon-document"></i>
                <span>告警列表</span>
                <el-tag v-if="tableData.length > 0" type="info" size="small" style="margin-left: 12px;">
                  共 {{ tableData.length }} 条
                </el-tag>
              </div>
            </div>
          </template>
          <el-table 
            :data="tableData" 
            class="alert-table"
            size="medium"
            border
            stripe
            v-loading="loading"
            element-loading-text="加载中...">
            <el-table-column prop="alarmId" label="告警ID" width="120" align="center"></el-table-column>
            <el-table-column prop="alarmType" label="告警类型" width="150" align="center"></el-table-column>
            <el-table-column prop="alarmLevel" label="告警等级" width="120" align="center">
              <template slot-scope="scope">
                <el-tag 
                  :type="getLevelType(scope.row.alarmLevel)" 
                  size="small">
                  {{ scope.row.alarmLevel }}
                </el-tag>
              </template>
            </el-table-column>
            <el-table-column prop="alarmContent" label="告警内容" min-width="200" show-overflow-tooltip></el-table-column>
            <el-table-column prop="alarmStatus" label="告警状态" width="120" align="center">
              <template slot-scope="scope">
                <el-tag 
                  :type="scope.row.alarmStatus == 2 ? 'success' : 'danger'" 
                  size="small">
                  {{ scope.row.alarmStatus == 2 ? '已解除' : '未解除' }}
                </el-tag>
              </template>
            </el-table-column>
            <el-table-column prop="deviceId" label="设备ID" width="120" align="center"></el-table-column>
            <el-table-column prop="releaseOperator" label="解除操作员" width="150" align="center"></el-table-column>
            <el-table-column label="操作" width="120" align="center" fixed="right">
              <template slot-scope="scope">
                <el-button 
                  type="primary" 
                  size="small" 
                  :disabled="scope.row.alarmStatus == 2"
                  @click="handleRelease(scope.row)">
                  {{ scope.row.alarmStatus == 2 ? '已解除' : '解除告警' }}
                </el-button>
              </template>
            </el-table-column>
          </el-table>
          
          <!-- 空状态 -->
          <el-empty 
            v-if="!loading && tableData.length === 0" 
            description="暂无告警数据"
            :image-size="120"
            style="padding: 40px 0;">
          </el-empty>
        </el-card>
      </el-main>
    </el-container>
  </div>
</template>

<script>
import axios from "axios";
import { baseUrl } from '@/api/url';
axios.defaults.baseURL = baseUrl;

export default {
  data() {
    return {
      loading: false,
      searchForm: {
        alarmId: '',
        alarmType: '',
        alarmLevel: '',
        alarmStatus: '',
        alarmContent: '',
        deviceId: '',
        releaseOperator: '',
        startTime: '',
        endTime: '',
      },
      tableData: [],
      startDate: '',
      startTime: '',
      endTime: '',
      value2: null
    }
  },
  methods: {
    getLevelType(level) {
      if (!level) return 'info';
      const levelStr = String(level).toLowerCase();
      if (levelStr.includes('高') || levelStr.includes('严重') || levelStr.includes('紧急')) {
        return 'danger';
      } else if (levelStr.includes('中') || levelStr.includes('警告')) {
        return 'warning';
      } else if (levelStr.includes('低') || levelStr.includes('一般')) {
        return 'info';
      }
      return 'info';
    },
    resetFilters() {
      this.searchForm = {
        alarmId: '',
        alarmType: '',
        alarmLevel: '',
        alarmStatus: '',
        alarmContent: '',
        deviceId: '',
        releaseOperator: '',
        startTime: '',
        endTime: '',
      };
      this.value2 = null;
      this.tableData = [];
    },
    search() {
      this.loading = true;
      const startTime = new Date(this.startTime);
      const endTime = new Date(this.endTime);
      const startDate = new Date(this.startDate);
      const de_formattedDate = startTime.toLocaleString('zh-CN', {
        year: 'numeric',
        month: '2-digit',
        day: '2-digit',
      }).replace(/\//g, '-');;
      const formattedDate = startDate.toLocaleString('zh-CN', {
        year: 'numeric',
        month: '2-digit',
        day: '2-digit',
      }).replace(/\//g, '-');;
      const formattedstartTime = startTime.toLocaleString('zh-CN', {
        hour: 'numeric',
        minute: 'numeric',
        second: 'numeric',
      }).replace(/\//g, '-');;
      const formattedendTime = endTime.toLocaleString('zh-CN', {
        hour: 'numeric',
        minute: 'numeric',
        second: 'numeric',
      }).replace(/\//g, '-');;
      const final_startTime = formattedDate + ' ' + formattedstartTime
      const final_endTime = formattedDate + ' ' + formattedendTime
      this.searchForm.startTime = "";
      this.searchForm.endTime = "";

      const token = localStorage.getItem('userToken')
      axios.post('/alarm/query', this.searchForm, {
          headers: {
            'token': localStorage.getItem('userToken'),
          },
        }
        ).then(res => {
        this.loading = false;
        if (res.data.code === 0) {
          this.tableData = res.data.data || [];
          if (this.tableData.length === 0) {
            this.$message.info('未查询到相关告警数据');
          }
        } else {
          this.$message.error(res.data.msg || '查询失败');
        }
      }).catch(err => {
        this.loading = false;
        this.$message.error('查询失败，请稍后重试');
      });
    },
    handleRelease(row) {
      axios.post('/alarm/release', { alarmId: row.alarmId }).then(res => {
        if (res.data.code === 0) {
          this.$message.success('解除告警成功');
          row.alarmStatus = 2;
        } else {
          this.$message.error(res.data.msg);
        }
      }).catch(err => {
        this.$message.error('解除告警失败，请稍后重试');
      });
    }
  }
}
</script>

<style scoped>
@import "../common_css/variables.css";
@import "../common_css/common.css";

.alert-container {
  width: 100%;
  height: 100%;
  background-color: var(--bg-tertiary);
  padding: var(--spacing-md);
  box-sizing: border-box;
}

.alert-layout {
  height: 100%;
  display: flex;
  flex-direction: column;
}

.filter-header {
  height: auto !important;
  padding: 0;
  margin-bottom: var(--spacing-md);
}

.filter-card {
  border-radius: var(--border-radius-large);
}

.filter-header-title {
  display: flex;
  align-items: center;
  gap: var(--spacing-sm);
  font-size: var(--font-size-h3);
  font-weight: 600;
  color: var(--text-primary);
}

.filter-header-title i {
  color: var(--danger-color);
  font-size: var(--font-size-large);
}

.alert-filter-form {
  padding: var(--spacing-md) 0;
}

.alert-filter-form :deep(.el-form-item) {
  margin-bottom: 0;
}

.alert-filter-form :deep(.el-form-item__label) {
  font-size: var(--font-size-base);
  color: var(--text-regular);
  font-weight: 500;
  width: 100px;
}

.full-width-input {
  width: 100%;
}

.content-main {
  flex: 1;
  padding: 0;
  overflow: hidden;
}

.table-card {
  height: 100%;
  display: flex;
  flex-direction: column;
}

.table-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.table-title {
  display: flex;
  align-items: center;
  gap: var(--spacing-sm);
  font-size: var(--font-size-h3);
  font-weight: 600;
  color: var(--text-primary);
}

.table-title i {
  color: var(--primary-color);
  font-size: var(--font-size-large);
}

.alert-table {
  width: 100%;
}

.alert-table :deep(.el-table__header) {
  background-color: var(--bg-secondary);
}

.alert-table :deep(.el-table th) {
  background-color: var(--bg-secondary) !important;
  color: var(--text-primary);
  font-weight: 600;
  font-size: var(--font-size-base);
}

.alert-table :deep(.el-table td) {
  color: var(--text-regular);
  font-size: var(--font-size-base);
}

.alert-table :deep(.el-table--striped .el-table__body tr.el-table__row--striped td) {
  background-color: #fafafa;
}

.alert-table :deep(.el-table__row:hover) {
  background-color: #f5f7fa;
}

.alert-table :deep(.el-table--border::after),
.alert-table :deep(.el-table--border::before),
.alert-table :deep(.el-table--border td),
.alert-table :deep(.el-table--border th) {
  border-color: var(--border-light);
}
</style>
