<template>
  <el-container style="height: 100%;">
    <el-header id="his" height="80px" style="display: flex; justify-content: left; align-items: center; font-size: 24px;">
      <el-form :inline="true" style="width: 100%;">
        <el-row :gutter="20">
          <el-col :span="4">
            <el-form-item label="监测地点">
              <el-select v-model="devicePlace" placeholder="请选择设备类型" @change="handleDevicePlaceChange">
                <el-option
                  v-for="item in pumpRooms"
                  :key="item.pump_id"
                  :label="item.community_name"
                  :value="item.pump_id"
                />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="4">
            <el-form-item label="监测类型">
              <el-select v-model="deviceType" placeholder="请选择设备名称" @change="handleDeviceTypeChange">
                <el-option
                  v-for="item in deviceTypes"
                  :key="item.value"
                  :label="item.label"
                  :value="item.value"
                />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="4">
            <el-form-item label="状态">
              <el-select v-model="stateType" placeholder="请选择状态">
                <el-option
                  v-for="item in stateTypes"
                  :key="item.value"
                  :label="item.label"
                  :value="item.value"
                />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="4">
            <el-form-item label="设备编号">
              <el-select v-model="deviceCode" placeholder="请选择设备编号" @visible-change="onDeviceNumClick" @change="onDeviceNumChange">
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
            <el-form-item label="时间选择">
              <el-date-picker
                v-model="value2"
                type="datetimerange"
                align="right"
                start-placeholder="开始日期"
                end-placeholder="结束日期"
                :default-time="['12:00:00', '08:00:00']"
              >
              </el-date-picker>
            </el-form-item>
          </el-col>
          <el-col :span="2">
            <el-form-item>
              <el-button type="primary" @click="get_wav">查询</el-button>
            </el-form-item>
          </el-col>
        </el-row>
      </el-form>
    </el-header>
    <el-main id="my_main" style="height: 100%; padding: 10px; margin: 0px">
      <el-card style="height: 100%;">
        <el-tabs v-model="activeName" @tab-click="handleClick">
          <el-tab-pane label="图表" name="first">
            <!-- 噪声部分，根据 showNoise 变量决定是否显示 -->
            <el-card v-show="showNoise" style="width: 100%; margin-bottom: 20px;">
              <template #header>
                <span style="font-size: 20px; color: black;">噪声变化图</span>
              </template>
              <div id="noiseChart" style="width: 100%; height: 400px;"></div>
            </el-card>
            <el-card v-show="showNoise" style="width: 100%;">
              <template #header>
                <span style="font-size: 20px; color: black;">噪声变化表</span>
              </template>
              <div style="overflow-y: scroll; height: 400px;">
                <el-table :data="noiseTableData" style="width: 100%;" :sticky-header="true">
                  <el-table-column prop="time" label="时间" width="150"></el-table-column>
                  <el-table-column prop="data_Leq" label="Leq" width="80"></el-table-column>
                  <el-table-column prop="data_Leq31" label="Leq31" width="80"></el-table-column>
                  <el-table-column prop="data_Leq62" label="Leq62" width="80"></el-table-column>
                  <el-table-column prop="data_Leq125" label="Leq125" width="80"></el-table-column>
                  <el-table-column prop="data_Leq250" label="Leq250" width="80"></el-table-column>
                  <el-table-column prop="data_Leq500" label="Leq500" width="80"></el-table-column>
                  <el-table-column prop="data_Leq1000" label="Leq1000" width="80"></el-table-column>
                  <el-table-column prop="data_Leq2000" label="Leq2000" width="80"></el-table-column>
                  <el-table-column prop="data_Leq4000" label="Leq4000" width="80"></el-table-column>
                </el-table>
              </div>
            </el-card>
            <!-- 振动部分，根据 showVibration 变量决定是否显示 -->
            <el-card v-show="showVibration" style="width: 100%; margin-bottom: 20px;">
              <template #header>
                <span style="font-size: 20px; color: black;">振动变化图</span>
              </template>
              <div id="vibrationChart" style="width: 100%; height: 400px;"></div>
            </el-card>
            <el-card v-show="showVibration" style="width: 100%;">
              <template #header>
                <span style="font-size: 20px; color: black;">振动变化表</span>
              </template>
              <div style="overflow-y: scroll; height: 400px;">
                <el-table :data="vibrationTableData" style="width: 100%;" :sticky-header="true">
                  <el-table-column prop="time" label="时间" width="150"></el-table-column>
                  <el-table-column prop="data_Leq" label="Leq" width="80"></el-table-column>
                  <el-table-column prop="data_Leq20" label="Leq20" width="80"></el-table-column>
                  <el-table-column prop="data_Leq50" label="Leq50" width="80"></el-table-column>
                  <el-table-column prop="data_Leq200" label="Leq200" width="80"></el-table-column>
                  <el-table-column prop="data_Leq500" label="Leq500" width="80"></el-table-column>
                </el-table>
              </div>
            </el-card>
          </el-tab-pane>
        </el-tabs>
      </el-card>
    </el-main>
  </el-container>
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
    // 监听显示状态变化，当图表显示/隐藏时调整尺寸
    showNoise(newVal) {
      if (newVal) {
        this.$nextTick(() => {
          if (this.noiseMyChart) {
            this.noiseMyChart.resize();
          }
        });
      }
    },
    showVibration(newVal) {
      if (newVal) {
        this.$nextTick(() => {
          if (this.vibrationMyChart) {
            this.vibrationMyChart.resize();
          }
        });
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
      
      if (!noiseChartElement || !vibrationChartElement) {
        console.warn('图表容器未找到，延迟初始化');
        setTimeout(() => this.initCharts(), 100);
        return;
      }

      // 初始化噪声图表
      if (!this.noiseMyChart) {
        this.noiseMyChart = echarts.init(noiseChartElement);
      }
      
      // 初始化振动图表
      if (!this.vibrationMyChart) {
        this.vibrationMyChart = echarts.init(vibrationChartElement);
      }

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

      this.noiseMyChart.setOption(noiseOption);
      this.vibrationMyChart.setOption(vibrationOption);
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
      } else {
        this.showVibration = false;
      }

      if (noiseData.length === 0 && vibrationData.length === 0) {
        this.$message.warning('未识别到有效数据');
      }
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

<style>
#his {
  background-color: #ffffff;
  box-sizing: border-box;
  flex-shrink: 0;
  text-align: left;
}

#my_main {
  background-color: #ffffff;
  box-sizing: border-box;
  flex-shrink: 0;
}

.el-form-item--mini.el-form-item,
.el-form-item--small.el-form-item {
  margin-bottom: 0px;
}

.el-table th {
  background-color: #f3f3f3!important;
}

.el-form-item__label {
  font-size: 20px;
}

.el-input--small {
  font-size: 18px;
}

.el-tabs__item {
  padding: 0 20px;
  height: 40px;
  box-sizing: border-box;
  line-height: 40px;
  display: inline-block;
  list-style: none;
  font-size: 20px;
  font-weight: 500;
  color: #303133;
  position: relative;
}

.el-card {
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.12)!important;
  border: 1px solid #ebeef5!important;
  margin-bottom: 15px;
}
</style>