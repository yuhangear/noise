<template>
  <div class="history-container">
    <el-container class="history-layout">
      <!-- 查询条件区域 -->
      <el-header class="filter-header">
        <el-card class="filter-card" shadow="never">
          <template #header>
            <div class="filter-header-title">
              <i class="el-icon-search"></i>
              <span>查询条件</span>
            </div>
          </template>
          <el-form :inline="true" class="history-filter-form">
            <el-row :gutter="16">
              <el-col :span="6">
                <el-form-item label="监测地点">
                  <el-select 
                    v-model="devicePlace" 
                    placeholder="请选择监测地点" 
                    @change="handleDevicePlaceChange"
                    class="full-width-select"
                    clearable>
                    <el-option
                      v-for="item in pumpRooms"
                      :key="item.pump_id"
                      :label="item.community_name"
                      :value="item.pump_id"
                    />
                  </el-select>
                </el-form-item>
              </el-col>
              <el-col :span="6">
                <el-form-item label="监测类型">
                  <el-select 
                    v-model="deviceType" 
                    placeholder="请选择监测类型" 
                    @change="handleDeviceTypeChange"
                    class="full-width-select"
                    clearable>
                    <el-option
                      v-for="item in deviceTypes"
                      :key="item.value"
                      :label="item.label"
                      :value="item.value"
                    />
                  </el-select>
                </el-form-item>
              </el-col>
              <el-col :span="6">
                <el-form-item label="设备编号">
                  <el-select 
                    v-model="deviceCode" 
                    placeholder="请选择设备编号" 
                    @visible-change="onDeviceNumClick" 
                    @change="onDeviceNumChange"
                    class="full-width-select"
                    clearable>
                    <el-option
                      v-for="item in deviceCodes"
                      :key="item.device_id"
                      :label="item.device_name"
                      :value="item.device_id"
                    />
                  </el-select>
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
                    class="full-width-select"
                    format="yyyy-MM-dd HH:mm:ss"
                    value-format="yyyy-MM-dd HH:mm:ss">
                  </el-date-picker>
                </el-form-item>
              </el-col>
            </el-row>
            <el-row :gutter="16" style="margin-top: 12px;">
              <el-col :span="24" style="text-align: right;">
                <el-button type="primary" icon="el-icon-search" @click="get_wav">查询</el-button>
                <el-button icon="el-icon-refresh" @click="resetFilters">重置</el-button>
              </el-col>
            </el-row>
          </el-form>
        </el-card>
      </el-header>
      <!-- 内容区域 -->
      <el-main class="content-main">
        <el-card class="content-card">
          <el-tabs v-model="activeName" @tab-click="handleClick" class="data-tabs">
            <el-tab-pane label="数据图表" name="first">
              <!-- 噪声部分，根据 showNoise 变量决定是否显示 -->
              <template v-if="showNoise">
                <el-card class="data-card" shadow="hover">
                  <template #header>
                    <div class="card-title">
                      <i class="el-icon-data-line"></i>
                      <span>噪声变化图</span>
                    </div>
                  </template>
                  <div id="noiseChart" class="chart-wrapper"></div>
                </el-card>
                <el-card class="data-card" shadow="hover">
                  <template #header>
                    <div class="card-title">
                      <i class="el-icon-document"></i>
                      <span>噪声变化表</span>
                    </div>
                  </template>
                  <div class="table-wrapper">
                    <el-table 
                      :data="noiseTableData" 
                      class="data-table"
                      :sticky-header="true"
                      border
                      stripe
                      max-height="400">
                      <el-table-column prop="time" label="时间" width="180" align="center"></el-table-column>
                      <el-table-column prop="data_Leq" label="Leq" width="100" align="center"></el-table-column>
                      <el-table-column prop="data_Leq31" label="Leq31" width="100" align="center"></el-table-column>
                      <el-table-column prop="data_Leq62" label="Leq62" width="100" align="center"></el-table-column>
                      <el-table-column prop="data_Leq125" label="Leq125" width="100" align="center"></el-table-column>
                      <el-table-column prop="data_Leq250" label="Leq250" width="100" align="center"></el-table-column>
                      <el-table-column prop="data_Leq500" label="Leq500" width="100" align="center"></el-table-column>
                      <el-table-column prop="data_Leq1000" label="Leq1000" width="100" align="center"></el-table-column>
                      <el-table-column prop="data_Leq2000" label="Leq2000" width="100" align="center"></el-table-column>
                      <el-table-column prop="data_Leq4000" label="Leq4000" width="100" align="center"></el-table-column>
                    </el-table>
                  </div>
                </el-card>
              </template>
              
              <!-- 振动部分，根据 showVibration 变量决定是否显示 -->
              <template v-if="showVibration">
                <el-card class="data-card" shadow="hover">
                  <template #header>
                    <div class="card-title">
                      <i class="el-icon-data-line"></i>
                      <span>振动变化图</span>
                    </div>
                  </template>
                  <div id="vibrationChart" class="chart-wrapper"></div>
                </el-card>
                <el-card class="data-card" shadow="hover">
                  <template #header>
                    <div class="card-title">
                      <i class="el-icon-document"></i>
                      <span>振动变化表</span>
                    </div>
                  </template>
                  <div class="table-wrapper">
                    <el-table 
                      :data="vibrationTableData" 
                      class="data-table"
                      :sticky-header="true"
                      border
                      stripe
                      max-height="400">
                      <el-table-column prop="time" label="时间" width="180" align="center"></el-table-column>
                      <el-table-column prop="data_Leq" label="Leq" width="100" align="center"></el-table-column>
                      <el-table-column prop="data_Leq20" label="Leq20" width="100" align="center"></el-table-column>
                      <el-table-column prop="data_Leq50" label="Leq50" width="100" align="center"></el-table-column>
                      <el-table-column prop="data_Leq200" label="Leq200" width="100" align="center"></el-table-column>
                      <el-table-column prop="data_Leq500" label="Leq500" width="100" align="center"></el-table-column>
                    </el-table>
                  </div>
                </el-card>
              </template>
              
              <!-- 无数据提示 -->
              <el-empty 
                v-if="!showNoise && !showVibration" 
                description="请选择设备并点击查询按钮获取数据"
                :image-size="120">
              </el-empty>
            </el-tab-pane>
          </el-tabs>
        </el-card>
      </el-main>
    </el-container>
  </div>
</template>

<script>
import * as echarts from 'echarts';
import { ref } from 'vue';
import axios from "axios";
import { baseUrl } from '@/api/url';

axios.defaults.baseURL = baseUrl;

export default {
  setup() {
    const audioList = ref([]);
    const audioPlayer = ref(null);

    const playAudio = () => {
      audioPlayer.value.play();
    };

    const pauseAudio = () => {
      audioPlayer.value.pause();
    };

    const stopAudio = () => {
      audioPlayer.value.pause();
      audioPlayer.value.currentTime = 0;
    };

    const changeVolume = (value) => {
      audioPlayer.value.volume = value;
    };

    const changeProgress = (value) => {
      audioPlayer.value.currentTime = value * audioPlayer.value.duration;
    };

    return {
      audioList,
      audioPlayer,
      playAudio,
      pauseAudio,
      stopAudio,
      changeVolume,
      changeProgress,
    };
  },
  data() {
    return {
      noiseMyChart: null,
      vibrationMyChart: null,
      progress: 0,
      imgSrc: "",
      devices: "",
      devicePlace: "",
      pumpRooms: [],
      deviceType: "",
      deviceTypes: [
        { value: '麦克风阵列', label: '麦克风阵列' },
        { value: '声级器', label: '声级器' },
        { value: '振动传感器', label: '振动传感器' }
      ],
      deviceCode: "",
      deviceCodes: [],
      selectedDevice: null, // 存储选中的设备信息
      stateType: "",
      stateTypes: [
        { value: '在线', label: '在线' },
        { value: '离线', label: '离线' }
      ],
      startDate: "",
      startTime: '',
      endTime: '',
      value2: null, // 时间范围选择器
      select_data: {
        deviceId: "",
        startTime: "",
        endTime: ""
      },
      activeName: 'first',
      noiseChartData: {
        series: []
      },
      vibrationChartData: {
        series: []
      },
      noiseTableData: [],
      vibrationTableData: [],
      audioList: [],
      showNoise: false,
      showVibration: false
    };
  },
  watch: {
    // 监听显示状态变化，当图表显示/隐藏时调整尺寸或销毁实例
    showNoise(newVal, oldVal) {
      if (newVal) {
        this.$nextTick(() => {
          if (this.noiseMyChart) {
            this.noiseMyChart.resize();
          }
        });
      } else if (oldVal && !newVal) {
        // 当 showNoise 从 true 变为 false 时，销毁图表实例
        if (this.noiseMyChart) {
          this.noiseMyChart.dispose();
          this.noiseMyChart = null;
        }
      }
    },
    showVibration(newVal, oldVal) {
      if (newVal) {
        this.$nextTick(() => {
          if (this.vibrationMyChart) {
            this.vibrationMyChart.resize();
          }
        });
      } else if (oldVal && !newVal) {
        // 当 showVibration 从 true 变为 false 时，销毁图表实例
        if (this.vibrationMyChart) {
          this.vibrationMyChart.dispose();
          this.vibrationMyChart = null;
        }
      }
    }
  },
  mounted() {
    this.fetchPumpRooms();
    this.fetchDevices();

    // 使用 nextTick 确保 DOM 渲染完成后再初始化图表
    this.$nextTick(() => {
      this.initCharts();
    });

    // 监听窗口大小变化，自动调整图表尺寸
    window.addEventListener('resize', this.handleResize);
  },
  beforeDestroy() {
    // 移除窗口大小变化监听器
    window.removeEventListener('resize', this.handleResize);
    // 销毁图表实例
    if (this.noiseMyChart) {
      this.noiseMyChart.dispose();
    }
    if (this.vibrationMyChart) {
      this.vibrationMyChart.dispose();
    }
  },
  methods: {
    initCharts() {
      const noiseChartElement = document.getElementById('noiseChart');
      const vibrationChartElement = document.getElementById('vibrationChart');
      
      // 初始化噪声图表
      if (noiseChartElement) {
        // 如果图表实例已存在，先销毁它（防止绑定到错误的 DOM）
        if (this.noiseMyChart) {
          this.noiseMyChart.dispose();
          this.noiseMyChart = null;
        }
        // 创建新的图表实例
        this.noiseMyChart = echarts.init(noiseChartElement);
        const noiseOption = {
          title: {
            text: ''
          },
          tooltip: {
            trigger: 'axis'
          },
          legend: {
            data: ['Leq', 'Leq31', 'Leq62', 'Leq125', 'Leq250', 'Leq500', 'Leq1000', 'Leq2000', 'Leq4000']
          },
          grid: {
            left: '3%',
            right: '4%',
            bottom: '3%',
            containLabel: true
          },
          toolbox: {
            feature: {
              saveAsImage: {}
            }
          },
          xAxis: {
            type: 'category',
            boundaryGap: false,
            data: []
          },
          yAxis: {
            type: 'value',
            min: 0,
            max: 100
          },
          series: [
            {
              name: 'Leq',
              type: 'line',
              data: []
            },
            {
              name: 'Leq31',
              type: 'line',
              data: []
            },
            {
              name: 'Leq62',
              type: 'line',
              data: []
            },
            {
              name: 'Leq125',
              type: 'line',
              data: []
            },
            {
              name: 'Leq250',
              type: 'line',
              data: []
            },
            {
              name: 'Leq500',
              type: 'line',
              data: []
            },
            {
              name: 'Leq1000',
              type: 'line',
              data: []
            },
            {
              name: 'Leq2000',
              type: 'line',
              data: []
            },
            {
              name: 'Leq4000',
              type: 'line',
              data: []
            }
          ]
        };
        this.noiseMyChart.setOption(noiseOption);
      }
      
      // 初始化振动图表
      if (vibrationChartElement) {
        // 如果图表实例已存在，先销毁它（防止绑定到错误的 DOM）
        if (this.vibrationMyChart) {
          this.vibrationMyChart.dispose();
          this.vibrationMyChart = null;
        }
        // 创建新的图表实例
        this.vibrationMyChart = echarts.init(vibrationChartElement);
        const vibrationOption = {
          title: {
            text: ''
          },
          tooltip: {
            trigger: 'axis'
          },
          legend: {
            data: ['Leq', 'Leq20', 'Leq50', 'Leq200', 'Leq500']
          },
          grid: {
            left: '3%',
            right: '4%',
            bottom: '3%',
            containLabel: true
          },
          toolbox: {
            feature: {
              saveAsImage: {}
            }
          },
          xAxis: {
            type: 'category',
            boundaryGap: false,
            data: []
          },
          yAxis: {
            type: 'value',
            min: 0,
            max: 100
          },
          series: [
            {
              name: 'Leq',
              type: 'line',
              data: []
            },
            {
              name: 'Leq20',
              type: 'line',
              data: []
            },
            {
              name: 'Leq50',
              type: 'line',
              data: []
            },
            {
              name: 'Leq200',
              type: 'line',
              data: []
            },
            {
              name: 'Leq500',
              type: 'line',
              data: []
            }
          ]
        };
        this.vibrationMyChart.setOption(vibrationOption);
      }
    },
    handleResize() {
      // 窗口大小变化时，调整图表尺寸
      if (this.noiseMyChart) {
        this.noiseMyChart.resize();
      }
      if (this.vibrationMyChart) {
        this.vibrationMyChart.resize();
      }
    },
    resizeCharts() {
      // 手动调整图表尺寸（在数据更新后调用）
      this.$nextTick(() => {
        if (this.noiseMyChart && this.showNoise) {
          this.noiseMyChart.resize();
        }
        if (this.vibrationMyChart && this.showVibration) {
          this.vibrationMyChart.resize();
        }
      });
    },
    fetchPumpRooms() {
      axios.post('/api/pump_rooms/', { action: 'get_all' })
      .then(response => {
          this.pumpRooms = response.data.data;
        })
      .catch(error => {
          console.error('获取泵房信息失败:', error);
        });
    },
    fetchDevices() {
      axios.post('/api/devices/', { action: 'query' })
      .then(response => {
          this.deviceCodes = response.data.data;
        })
      .catch(error => {
          console.error('获取设备列表失败:', error);
        });
    },
    handleDevicePlaceChange() {
      // 根据选择的监测地点过滤设备
      this.filterDevicesByPlace();
    },
    handleDeviceTypeChange() {
      // 根据选择的监测类型过滤设备
      this.filterDevicesByType();
    },
    filterDevicesByPlace() {
      if (!this.devicePlace) {
        this.fetchDevices();
        return;
      }
      this.deviceCodes = this.devices.filter(device => device.pump_id === this.devicePlace);
    },
    filterDevicesByType() {
      if (!this.deviceType) {
        this.fetchDevices();
        return;
      }
      this.deviceCodes = this.devices.filter(device => device.device_type === this.deviceType);
    },
    onDeviceNumClick() {
      this.fetchDevices();
    },
    onDeviceNumChange(deviceId) {
      // 设备编号改变时，获取设备信息并判断设备类型
      if (deviceId) {
        const selectedDevice = this.deviceCodes.find(device => device.device_id == deviceId);
        if (selectedDevice) {
          this.selectedDevice = selectedDevice;
          // 根据设备类型设置显示状态
          if (selectedDevice.device_type === '麦克风阵列' || selectedDevice.device_type === '声级器') {
            this.showNoise = true;
            this.showVibration = false;
          } else if (selectedDevice.device_type === '振动传感器') {
            this.showNoise = false;
            this.showVibration = true;
          } else {
            this.showNoise = false;
            this.showVibration = false;
          }
        }
      } else {
        this.selectedDevice = null;
        this.showNoise = false;
        this.showVibration = false;
      }
      
      // 设备切换后，调整图表尺寸（因为显示/隐藏状态可能改变了）
      this.$nextTick(() => {
        this.resizeCharts();
      });
    },
    get_wav() {
      // 检查必要参数
      if (!this.deviceCode) {
        this.$message.warning('请选择设备编号');
        return;
      }
      if (!this.value2 || !this.value2[0] || !this.value2[1]) {
        this.$message.warning('请选择时间范围');
        return;
      }

      const formatDate = (date) => {
        const year = date.getFullYear();
        const month = String(date.getMonth() + 1).padStart(2, '0');
        const day = String(date.getDate()).padStart(2, '0');
        const hours = String(date.getHours()).padStart(2, '0');
        const minutes = String(date.getMinutes()).padStart(2, '0');
        const seconds = String(date.getSeconds()).padStart(2, '0');
        return `${year}-${month}-${day}T${hours}:${minutes}:${seconds}Z`;
      };
      
      const startTime = new Date(this.value2[0]);
      const endTime = new Date(this.value2[1]);
      console.log("时间", startTime, endTime);
      const formattedStartTime = formatDate(startTime);
      const formattedEndTime = formatDate(endTime);

      console.log("查询参数:", {
        device_id: this.deviceCode,
        start_time: formattedStartTime,
        end_time: formattedEndTime
      });

      axios.get('/api/influxdb/query', {
        params: {
          device_id: this.deviceCode,
          start_time: formattedStartTime,
          end_time: formattedEndTime
        }
      })
      .then((res) => {
          console.log("查询响应:", res.data);
          if (res.data.code === 0) {
            // 处理查询结果，更新图表和表格数据
            this.processQueryResult(res.data.data);
          } else {
            this.$message.error(res.data.message || '查询失败');
          }
        })
      .catch((err) => {
          console.error("查询错误:", err);
          const errorMessage = (err.response && err.response.data && err.response.data.message) || err.message || '未知错误';
          this.$message.error('查询失败: ' + errorMessage);
        });
    },
    processQueryResult(data) {
      console.log("处理查询结果，原始数据:", data);
      
      if (!data || (Array.isArray(data) && data.length === 0)) {
        this.$message.warning('未查询到数据');
        return;
      }

      const newData = Array.isArray(data) ? data : [data];
      const noiseData = [];
      const vibrationData = [];

      // 根据实际字段判断是噪声数据还是振动数据
      // 噪声数据包含: Leq31, Leq62, Leq125 等
      // 振动数据包含: Leq20, Leq50, Leq200 等
      newData.forEach(item => {
        // 检查字段是否存在（使用更健壮的检查方式）
        const hasLeq20 = 'Leq20' in item && item.Leq20 != null;
        const hasLeq50 = 'Leq50' in item && item.Leq50 != null;
        const hasLeq200 = 'Leq200' in item && item.Leq200 != null;
        const hasLeq31 = 'Leq31' in item && item.Leq31 != null;
        const hasLeq62 = 'Leq62' in item && item.Leq62 != null;
        const hasLeq125 = 'Leq125' in item && item.Leq125 != null;
        const hasLeq250 = 'Leq250' in item && item.Leq250 != null;
        const hasLeq1000 = 'Leq1000' in item && item.Leq1000 != null;
        const hasLeq4000 = 'Leq4000' in item && item.Leq4000 != null;
        
        // 检查是否有振动数据的特征字段
        if (hasLeq20 || hasLeq50 || hasLeq200) {
          vibrationData.push(item);
        } else if (hasLeq31 || hasLeq62 || hasLeq125 || hasLeq250 || hasLeq1000 || hasLeq4000) {
          // 噪声数据特征：包含 Leq31, Leq62, Leq125, Leq250, Leq1000, Leq4000 等
          noiseData.push(item);
        } else if ('Leq' in item && item.Leq != null) {
          // 如果只有 Leq，根据设备类型判断
          if (this.selectedDevice) {
            if (this.selectedDevice.device_type === '振动传感器') {
              vibrationData.push(item);
            } else {
              noiseData.push(item);
            }
          } else {
            // 如果没有选择设备，默认根据其他字段判断
            // 如果有 Leq2000 或其他噪声特征字段，判断为噪声
            if ('Leq2000' in item || 'Leq250' in item) {
              noiseData.push(item);
            } else {
              // 默认判断为噪声数据（因为大多数设备是噪声传感器）
              noiseData.push(item);
            }
          }
        }
      });
      
      console.log(`📊 数据分类结果: 噪声数据 ${noiseData.length} 条, 振动数据 ${vibrationData.length} 条`);

      // 根据数据内容更新显示状态
      if (noiseData.length > 0) {
        this.showNoise = true;
        this.showVibration = false;
        
        // 格式化噪声数据表格
        this.noiseTableData = noiseData.map(item => {
          // 格式化时间显示
          let timeStr = item.time || '';
          if (timeStr.includes('T')) {
            timeStr = timeStr.replace('T', ' ').replace('Z', '');
          }
          
          return {
            time: timeStr,
            data_Leq: item.Leq || null,
            data_Leq31: item.Leq31 || null,
            data_Leq62: item.Leq62 || null,
            data_Leq125: item.Leq125 || null,
            data_Leq250: item.Leq250 || null,
            data_Leq500: item.Leq500 || null,
            data_Leq1000: item.Leq1000 || null,
            data_Leq2000: item.Leq2000 || null,
            data_Leq4000: item.Leq4000 || null
          };
        });

        // 使用 $nextTick 确保 DOM 渲染完成后再初始化图表
        this.$nextTick(() => {
          // 确保图表已初始化
          this.initCharts();
          
          // 更新噪声图表
          const noiseXAxisData = noiseData.map(item => {
            let timeStr = item.time || '';
            if (timeStr.includes('T')) {
              timeStr = timeStr.replace('T', ' ').replace('Z', '');
              // 只显示时分秒
              if (timeStr.includes(' ')) {
                timeStr = timeStr.split(' ')[1] || timeStr;
              }
            }
            return timeStr;
          });
          
          const noiseSeriesData = [
            { name: 'Leq', data: noiseData.map(item => item.Leq || null) },
            { name: 'Leq31', data: noiseData.map(item => item.Leq31 || null) },
            { name: 'Leq62', data: noiseData.map(item => item.Leq62 || null) },
            { name: 'Leq125', data: noiseData.map(item => item.Leq125 || null) },
            { name: 'Leq250', data: noiseData.map(item => item.Leq250 || null) },
            { name: 'Leq500', data: noiseData.map(item => item.Leq500 || null) },
            { name: 'Leq1000', data: noiseData.map(item => item.Leq1000 || null) },
            { name: 'Leq2000', data: noiseData.map(item => item.Leq2000 || null) },
            { name: 'Leq4000', data: noiseData.map(item => item.Leq4000 || null) }
          ];

          if (this.noiseMyChart) {
            this.noiseMyChart.setOption({
              xAxis: {
                data: noiseXAxisData
              },
              series: noiseSeriesData,
              yAxis: {
                type: 'value',
                min: 0,
                max: 100
              }
            });
            
            // 数据更新后，调整图表尺寸
            this.resizeCharts();
          }
        });
      } else {
        this.showNoise = false;
      }

      // 处理振动数据
      if (vibrationData.length > 0) {
        this.showNoise = false;
        this.showVibration = true;
        
        // 格式化振动数据表格
        this.vibrationTableData = vibrationData.map(item => {
          // 格式化时间显示
          let timeStr = item.time || '';
          if (timeStr.includes('T')) {
            timeStr = timeStr.replace('T', ' ').replace('Z', '');
          }
          
          return {
            time: timeStr,
            data_Leq: item.Leq || null,
            data_Leq20: item.Leq20 || null,
            data_Leq50: item.Leq50 || null,
            data_Leq200: item.Leq200 || null,
            data_Leq500: item.Leq500 || null
          };
        });

        // 使用 $nextTick 确保 DOM 渲染完成后再初始化图表
        this.$nextTick(() => {
          // 确保图表已初始化
          this.initCharts();
          
          // 更新振动图表
          const vibrationXAxisData = vibrationData.map(item => {
            let timeStr = item.time || '';
            if (timeStr.includes('T')) {
              timeStr = timeStr.replace('T', ' ').replace('Z', '');
              // 只显示时分秒
              if (timeStr.includes(' ')) {
                timeStr = timeStr.split(' ')[1] || timeStr;
              }
            }
            return timeStr;
          });
          
          const vibrationSeriesData = [
            { name: 'Leq', data: vibrationData.map(item => item.Leq || null) },
            { name: 'Leq20', data: vibrationData.map(item => item.Leq20 || null) },
            { name: 'Leq50', data: vibrationData.map(item => item.Leq50 || null) },
            { name: 'Leq200', data: vibrationData.map(item => item.Leq200 || null) },
            { name: 'Leq500', data: vibrationData.map(item => item.Leq500 || null) }
          ];

          if (this.vibrationMyChart) {
            this.vibrationMyChart.setOption({
              xAxis: {
                data: vibrationXAxisData
              },
              series: vibrationSeriesData,
              yAxis: {
                type: 'value',
                min: 0,
                max: 100
              }
            });
            
            // 数据更新后，调整图表尺寸
            this.resizeCharts();
          }
        });
      } else {
        this.showVibration = false;
      }

      if (noiseData.length === 0 && vibrationData.length === 0) {
        this.$message.warning('未识别到有效数据');
      }
    },
    resetFilters() {
      this.devicePlace = '';
      this.deviceType = '';
      this.deviceCode = '';
      this.stateType = '';
      this.value2 = null;
      // 先销毁图表实例，再设置显示状态为 false
      if (this.noiseMyChart) {
        this.noiseMyChart.dispose();
        this.noiseMyChart = null;
      }
      if (this.vibrationMyChart) {
        this.vibrationMyChart.dispose();
        this.vibrationMyChart = null;
      }
      this.showNoise = false;
      this.showVibration = false;
      this.noiseTableData = [];
      this.vibrationTableData = [];
    },
    search() {
      console.log('查询');
    },
    export() {
      console.log('导出');
    },
    reset() {
      console.log('重置');
    },
    handleClick(tab, event) {
      console.log(tab, event);
    },
    updateProgress() {
      this.progress = this.audioPlayer.currentTime / this.audioPlayer.duration;
    },
    handleRowClick(row) {
      this.$nextTick(() => {
        this.audioPlayer.src = row.path;
        this.audioPlayer.play();

        this.imgSrc = row.img_path;
        this.audioPlayer.addEventListener('timeupdate', this.updateProgress);
      });
    }
  }
}
</script>

<style scoped>
@import "../common_css/variables.css";
@import "../common_css/common.css";

.history-container {
  width: 100%;
  height: 100%;
  background-color: var(--bg-tertiary);
  padding: var(--spacing-md);
  box-sizing: border-box;
}

.history-layout {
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
  color: var(--primary-color);
  font-size: var(--font-size-large);
}

.history-filter-form {
  padding: var(--spacing-md) 0;
}

.history-filter-form :deep(.el-form-item) {
  margin-bottom: 0;
}

.history-filter-form :deep(.el-form-item__label) {
  font-size: var(--font-size-base);
  color: var(--text-regular);
  font-weight: 500;
  width: 90px;
}

.full-width-select {
  width: 100%;
}

.content-main {
  flex: 1;
  padding: 0;
  overflow: hidden;
}

.content-card {
  height: 100%;
  display: flex;
  flex-direction: column;
}

.data-tabs {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.data-tabs :deep(.el-tabs__header) {
  margin-bottom: var(--spacing-md);
}

.data-tabs :deep(.el-tabs__item) {
  font-size: var(--font-size-base);
  font-weight: 500;
  padding: 0 var(--spacing-lg);
  height: 40px;
  line-height: 40px;
}

.data-tabs :deep(.el-tabs__content) {
  flex: 1;
  overflow-y: auto;
}

.data-card {
  margin-bottom: var(--spacing-lg);
}

.data-card:last-child {
  margin-bottom: 0;
}

.card-title {
  display: flex;
  align-items: center;
  gap: var(--spacing-sm);
  font-size: var(--font-size-h4);
  font-weight: 600;
  color: var(--text-primary);
}

.card-title i {
  color: var(--primary-color);
  font-size: var(--font-size-large);
}

.chart-wrapper {
  width: 100%;
  height: 400px;
  min-height: 400px;
}

.table-wrapper {
  width: 100%;
}

.data-table {
  width: 100%;
}

.data-table :deep(.el-table__header) {
  background-color: var(--bg-secondary);
}

.data-table :deep(.el-table th) {
  background-color: var(--bg-secondary) !important;
  color: var(--text-primary);
  font-weight: 600;
}

.data-table :deep(.el-table--striped .el-table__body tr.el-table__row--striped td) {
  background-color: #fafafa;
}

.data-table :deep(.el-table__row:hover) {
  background-color: #f5f7fa;
}

/* 空状态样式 */
.el-empty {
  padding: var(--spacing-xxl) 0;
}
</style>