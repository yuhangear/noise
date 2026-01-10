<template>
  <div id="app">
    <el-container style="width: 100%; height:98% ;">
      <el-header id="ale" height="80px" style="display: flex; background-color: #f5f7fa; padding: 20px;">
        <el-form :inline="true" :model="searchForm" class="demo-form-inline" style="width: 100%; display: flex; align-items: center;">
          <el-row :gutter="20" style="flex: 1;">
            <!-- Alarm ID -->
            <el-col :span="6">
              <el-input v-model="searchForm.alarmId" placeholder="请输入告警ID" style="width: 100%;" size="small" class="input-bordered"></el-input>
            </el-col>
            <!-- Alarm Type -->
            <el-col :span="6">
              <el-input v-model="searchForm.alarmType" placeholder="请输入告警类型" style="width: 100%;" size="small" class="input-bordered"></el-input>
            </el-col>
            <!-- Alarm Level -->
            <el-col :span="6">
              <el-input v-model="searchForm.alarmLevel" placeholder="请输入告警等级" style="width: 100%;" size="small" class="input-bordered"></el-input>
            </el-col>
            <!-- Alarm Status -->
            <el-col :span="6">
              <el-input v-model="searchForm.alarmStatus" placeholder="请输入告警状态" style="width: 100%;" size="small" class="input-bordered"></el-input>
            </el-col>
          </el-row>
          <el-row :gutter="20" style="flex: 1; margin-top: 10px;">
            <!-- Alarm Content -->
            <el-col :span="6">
              <el-input v-model="searchForm.alarmContent" placeholder="请输入告警内容" style="width: 100%;" size="small" class="input-bordered"></el-input>
            </el-col>
            <!-- Device ID -->
            <el-col :span="6">
              <el-input v-model="searchForm.deviceId" placeholder="请输入设备ID" style="width: 100%;" size="small" class="input-bordered"></el-input>
            </el-col>
            <!-- Release Operator -->
            <el-col :span="6">
              <el-input v-model="searchForm.releaseOperator" placeholder="请输入解除操作员" style="width: 100%;" size="small" class="input-bordered"></el-input>
            </el-col>
            <!-- Date Picker -->
            <el-col :span="6">
              <el-date-picker
                v-model="value2"
                type="datetimerange"
                align="right"
                start-placeholder="开始日期"
                end-placeholder="结束日期"
                :default-time="['12:00:00', '08:00:00']"
                style="width: 100%;"
                size="small"
                class="input-bordered">
              </el-date-picker>
            </el-col>
          </el-row>
        </el-form>
        <el-button type="primary" @click="search" style="margin-left: 10px;">查询</el-button>
      </el-header>

      <el-main style="padding: 20px;">
        <el-card shadow="always" style="padding: 20px; background-color: #fff; border-radius: 8px;">
          <el-table :data="tableData" style="width: 100%; border-radius: 8px;" size="medium">
            <el-table-column prop="alarmId" label="告警ID"></el-table-column>
            <el-table-column prop="alarmType" label="告警类型"></el-table-column>
            <el-table-column prop="alarmLevel" label="告警等级"></el-table-column>
            <el-table-column prop="alarmContent" label="告警内容"></el-table-column>
            <el-table-column prop="alarmStatus" label="告警状态"></el-table-column>
            <el-table-column prop="deviceId" label="设备ID"></el-table-column>
            <el-table-column prop="releaseOperator" label="解除操作员"></el-table-column>
            <el-table-column label="操作">
              <template slot-scope="scope">
                <el-button type="text" @click="handleRelease(scope.row)">解除告警</el-button>
              </template>
            </el-table-column>
          </el-table>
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
      endTime: ''
    }
  },
  methods: {
    search() {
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
        if (res.data.code === 0) {
          this.tableData = res.data.data;
        } else {
          this.$message.error(res.data.msg);
        }
      }).catch(err => {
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

<style>
/* Style for input borders */
.input-bordered .el-input__inner {
  border-radius: 8px;
  border: 1px solid #dcdfe6;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

/* Style for the header */
#ale {
  background-color: #ffffff;
  padding: 20px;
  box-sizing: border-box;
  flex-shrink: 0;
  text-align: left;
}

/* Style for cards */
.el-card {
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
  border-radius: 8px;
}

/* Table cell borders */
.el-table .cell {
  border-right: 1px solid #ebeef5;
}

/* Margin between elements */
.el-main {
  padding: 20px;
}
</style>
