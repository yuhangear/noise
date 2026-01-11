<template>
  <div class="live-monitor-container">
    <el-container class="main-container">
      <!-- 左侧部分 -->
      <el-aside width="320px" class="left-aside">
        <el-card class="left-card">
          <!-- 切换地点选择器 -->
          <div class="card-section">
            <h3 class="section-title">地点选择</h3>
            <el-form :model="form" class="location-form">
              <el-form-item label="切换地点" prop="selectedLocation" class="form-item-custom">
                <el-select 
                  v-model="selectedLocation" 
                  @change="fetchPumpRoomInfo" 
                  placeholder="请选择地点"
                  class="full-width-select">
                  <el-option 
                    v-for="pumpRoom in pumpRooms" 
                    :key="pumpRoom.pump_id" 
                    :label="pumpRoom.community_name" 
                    :value="pumpRoom.pump_id">
                  </el-option>
                </el-select>
              </el-form-item>
            </el-form>
          </div>

          <!-- 泵房信息 -->
          <div class="card-section">
            <h3 class="section-title">泵房信息</h3>
            <el-table 
              :data="pumpRoomInfoTableData" 
              border 
              class="info-table"
              size="small">
              <el-table-column prop="label" label="信息项" width="110" align="center"></el-table-column>
              <el-table-column prop="value" label="详情" align="left"></el-table-column>
            </el-table>
          </div>

          <!-- 设备统计 -->
          <div class="card-section">
            <h3 class="section-title">设备统计</h3>
            <el-row :gutter="12" class="stats-row">
              <el-col :span="8" v-for="stat in deviceStats" :key="stat.key">
                <div class="stat-card">
                  <div class="stat-value">{{ stat.value || 0 }}</div>
                  <div class="stat-label">{{ stat.desc }}</div>
                </div>
              </el-col>
            </el-row>
          </div>

          <!-- 噪声超阈值统计 -->
          <div class="card-section">
            <h3 class="section-title">噪声超阈值情况</h3>
            <div 
              id="threshold-overview-chart" 
              class="threshold-chart-container">
            </div>
          </div>

          <!-- 地理位置 -->
          <div class="card-section">
            <h3 class="section-title">地理位置</h3>
            <div class="map-container">
              <el-amap
                vid="amapContainer"
                :zoom="zoom"
                :events="events"
                class="amap-container"
              ></el-amap>
            </div>
          </div>
        </el-card>
      </el-aside>

      <!-- 右侧部分 -->
      <el-main class="right-main">
        <el-card class="right-card">
          <!-- 设备类型选择器 -->
          <div class="filter-section">
            <el-form :model="form" :inline="true" class="filter-form">
              <el-form-item label="设备类型" prop="selectedType">
                <el-select 
                  v-model="selectedType" 
                  @change="filterCharts" 
                  placeholder="请选择设备类型"
                  class="device-type-select">
                  <el-option label="全部" value=""></el-option>
                  <el-option label="麦克风阵列" value="麦克风阵列"></el-option>
                  <el-option label="振动传感器" value="振动传感器"></el-option>
                </el-select>
              </el-form-item>
            </el-form>
          </div>

          <!-- 设备列表 -->
          <div class="device-list">
            <el-card 
              v-for="(device, index) in filteredDevices" 
              :key="device.device_id" 
              class="device-card"
              v-show="isDeviceVisible(index)">
              <template #header>
                <div class="device-header">
                  <span class="device-name">{{ device.device_name }}</span>
                  <el-tag :type="device.device_type === '麦克风阵列' ? 'primary' : 'success'" size="small">
                    {{ device.device_type }}
                  </el-tag>
                </div>
              </template>
              <el-row :gutter="16" class="chart-row">
                <!-- 左侧：实时数据仪表盘 -->
                <el-col :span="8">
                  <el-card class="chart-card" shadow="never">
                    <template #header>
                      <div class="chart-header">实时数据 - Leq 仪表盘</div>
                    </template>
                    <div 
                      :id="'gauge-chart-' + device.device_id" 
                      class="chart-container">
                    </div>
                  </el-card>
                </el-col>

                <!-- 中间：历史数据折线图 -->
                <el-col :span="8">
                  <el-card class="chart-card" shadow="never">
                    <template #header>
                      <div class="chart-header">历史数据 - Leq 趋势图（过去24小时）</div>
                    </template>
                    <div 
                      :id="'history-chart-' + device.device_id" 
                      class="chart-container">
                    </div>
                  </el-card>
                </el-col>

                <!-- 右侧：频率柱状图 -->
                <el-col :span="8">
                  <el-card class="chart-card" shadow="never">
                    <template #header>
                      <div class="chart-header">频率分布图</div>
                    </template>
                    <div 
                      :id="'freq-chart-' + device.device_id" 
                      class="chart-container">
                    </div>
                  </el-card>
                </el-col>
              </el-row>
            </el-card>
          </div>

          <!-- 翻页组件 -->
          <div class="pagination-wrapper">
              <el-pagination
                :current-page="currentPage"
                :page-sizes="[2]"
                :page-size="itemsPerPage"
                layout="prev, pager, next"
                :total="filteredDevices.length"
                @current-change="handleCurrentChange"
                class="device-pagination">
            </el-pagination>
          </div>
        </el-card>
      </el-main>
    </el-container>
  </div>
</template>

<script>
import * as echarts from 'echarts';
import { ref, onMounted, onUnmounted } from 'vue';
import axios from "axios";
import { baseUrl } from '@/api/url';
import { lazyAMapApiLoaderInstance } from "vue-amap";

axios.defaults.baseURL = baseUrl;

export default {
  setup() {
    // 可以在此添加组合式 API 的逻辑
  },
  data() {
    return {
      map: null,
      zoom: 16,
      events: {},
      x: 112.878195,
      y: 28.127159,
      activeName1: "",
      activeName2: "",
      ws: null,
      waterOutToday: {
        "syq-001": 30,
        "syq-002": 30,
      },
      messages: ref([]),
      selectedLocation: null,
      selectedType: '',
      chartInstances: {},
      devices: [],
      pumpRooms: [],
      pumpRoomInfo: {},
      noise_data: [],
      noise_times: [],
      chart: null,
      vxData: {},
      vyData: {},
      vzData: {},
      times: {},
      currentPage: 1,
      itemsPerPage: 2,
      wsInstances: {},
      form: {},
      // 存储完整的设备数据
      deviceLatestData: {}, // { device_id: { time, data: {...} } }
      deviceHistoryData: {}, // { device_id: [{ time, data: {...} }] }，最多保存20条
      device24hHistoryData: {}, // { device_id: [{ time, Leq }] }，24小时历史数据
      use24hHistoryData: {}, // { device_id: boolean }，是否使用24小时历史数据
      frequencyChartInstances: {}, // 频率柱状图实例
      gaugeChartInstances: {}, // 仪表盘图表实例
      historyChartInstances: {}, // 历史数据折线图实例
      thresholdOverviewChart: null, // 噪声超阈值统计图表实例
      // 噪声超阈值统计数据（写死的数据）
      thresholdOverData: {
        normal: 5,      // 正常设备数量
        warning: 3,     // 警告（接近阈值）设备数量
        exceed: 2       // 超过阈值设备数量
      }
    };
  },
  mounted() {
    window.set_location = this.set_location;
    lazyAMapApiLoaderInstance.load().then(() => {
      this.map = new AMap.Map("amapContainer", {
        center: new AMap.LngLat(this.x, this.y),
        zoom: this.zoom,
      });
      var marker = new AMap.Marker({
        map: this.map,
        icon: "https://webapi.amap.com/theme/v1.3/markers/n/mark_b.png",
        position: [this.x, this.y],
      });
      marker.setMap(this.map);
    });
    // 先获取泵房信息，然后根据泵房信息获取设备
    this.fetchPumpRoomInfo();
    // 初始化噪声超阈值图表
    this.$nextTick(() => {
      this.initThresholdOverviewChart();
    });
  },
  beforeUnmount() {
    // 组件卸载前清理所有资源
    this.cleanupChartsAndWebSockets();
    if (this.map) {
      this.map.destroy();
    }
    if (this.thresholdOverviewChart) {
      window.removeEventListener('resize', this.handleThresholdChartResize);
      this.thresholdOverviewChart.dispose();
      this.thresholdOverviewChart = null;
    }
  },
  beforeDestroy() {
    // Vue 2 兼容性
    this.cleanupChartsAndWebSockets();
    if (this.map) {
      this.map.destroy();
    }
    if (this.thresholdOverviewChart) {
      window.removeEventListener('resize', this.handleThresholdChartResize);
      this.thresholdOverviewChart.dispose();
      this.thresholdOverviewChart = null;
    }
  },
  computed: {
    filteredDevices() {
      if (this.selectedType === '') {
        return this.devices;
      }
      return this.devices.filter(device => device.device_type === this.selectedType);
    },
    pumpRoomInfoTableData() {
      return [
        { label: '小区名称', value: this.pumpRoomInfo.community_name },
        { label: '地点', value: this.pumpRoomInfo.location },
        { label: '隔音罩数量', value: this.pumpRoomInfo.soundproof_cover_count },
        { label: '供水方式', value: this.pumpRoomInfo.water_supply_type },
        { label: '水泵机组个数', value: this.pumpRoomInfo.pump_unit_count },
        { label: '水泵额定功率', value: `${this.pumpRoomInfo.pump_rated_power}KW` }
      ];
    },
    deviceStats() {
      return [
        { key: 'total', icon: '@/assets/1.png', value: this.pumpRoomInfo.total_devices, desc: '总设备数' },
        { key: 'online', icon: '@/assets/2.png', value: this.pumpRoomInfo.online_devices, desc: '在线数量' },
        { key: 'offline', icon: '@/assets/3.png', value: this.pumpRoomInfo.total_devices - this.pumpRoomInfo.online_devices, desc: '离线数量' }
      ];
    }
  },
  methods: {
    // 颜色插值函数，用于生成渐变色
    interpolateColor(color1, color2, ratio) {
      // 将十六进制颜色转换为RGB
      const hexToRgb = (hex) => {
        const result = /^#?([a-f\d]{2})([a-f\d]{2})([a-f\d]{2})$/i.exec(hex);
        return result ? {
          r: parseInt(result[1], 16),
          g: parseInt(result[2], 16),
          b: parseInt(result[3], 16)
        } : null;
      };
      
      const rgb1 = hexToRgb(color1);
      const rgb2 = hexToRgb(color2);
      
      if (!rgb1 || !rgb2) return color1;
      
      const r = Math.round(rgb1.r + (rgb2.r - rgb1.r) * ratio);
      const g = Math.round(rgb1.g + (rgb2.g - rgb1.g) * ratio);
      const b = Math.round(rgb1.b + (rgb2.b - rgb1.b) * ratio);
      
      return `rgb(${r}, ${g}, ${b})`;
    },
    // 加深颜色函数
    darkenColor(hex, amount) {
      const result = /^#?([a-f\d]{2})([a-f\d]{2})([a-f\d]{2})$/i.exec(hex);
      if (!result) return hex;
      
      const r = Math.max(0, parseInt(result[1], 16) - Math.round(255 * amount));
      const g = Math.max(0, parseInt(result[2], 16) - Math.round(255 * amount));
      const b = Math.max(0, parseInt(result[3], 16) - Math.round(255 * amount));
      
      return `rgb(${r}, ${g}, ${b})`;
    },
    async fetchDevices(pumpId = null) {
      const requestData = { action: 'query' };
      
      // 如果提供了 pump_id，则传递给后端进行过滤
      if (pumpId) {
        requestData.pump_id = pumpId;
      }
      
      try {
        const response = await axios.post('/api/devices/', requestData);
        if (response.data.code === 0) {
          // 过滤掉麦克风阵列设备
          // this.devices = response.data.data.filter(device => device.device_type !== '麦克风阵列');
          this.devices = response.data.data
          // 如果没有传递 pump_id，在前端进行过滤
          if (!pumpId && this.pumpRoomInfo && this.pumpRoomInfo.pump_id) {
            this.devices = this.devices.filter(device => device.pump_id == this.pumpRoomInfo.pump_id);
          }
          
          console.log("设备列表", this.devices);
        } else {
          console.error('获取设备列表失败:', response.data.message);
        }
      } catch (error) {
          console.error('获取设备列表失败:', error);
      }
    },
    async fetch24hHistoryData(device) {
      /**
       * 查询过去24小时的历史数据
       * 如果查询到数据，更新图表；如果没有，保持原功能
       */
      try {
        const response = await axios.get('/api/influxdb/query_24h', {
          params: {
            device_id: device.device_id
          }
        });
        
        if (response.data.code === 0 && response.data.data && response.data.data.length > 0) {
          // 查询到数据，使用24小时数据
          const deviceIdKey = String(device.device_id);
          this.$set(this.device24hHistoryData, deviceIdKey, response.data.data);
          this.$set(this.use24hHistoryData, deviceIdKey, true);
          
          console.log(`设备 ${device.device_id} 查询到24小时历史数据:`, response.data.data.length, '条');
          
          // 更新历史数据图表
          if (this.historyChartInstances[device.device_id]) {
            this.renderHistoryChart(device, this.historyChartInstances[device.device_id], response.data.data, true);
          }
        } else {
          // 没有查询到数据，保持原功能
          const deviceIdKey = String(device.device_id);
          this.$set(this.use24hHistoryData, deviceIdKey, false);
          console.log(`设备 ${device.device_id} 未查询到24小时历史数据，使用实时数据`);
        }
      } catch (error) {
        console.error(`设备 ${device.device_id} 查询24小时历史数据失败:`, error);
        // 查询失败，保持原功能
        const deviceIdKey = String(device.device_id);
        this.$set(this.use24hHistoryData, deviceIdKey, false);
      }
    },
    async fetchPumpRoomInfo() {
      try {
        // 切换地点时，先清理旧的连接和图表
        this.cleanupChartsAndWebSockets();
        
        const response = await axios.post('/api/pump_rooms/', {
          action: 'get_all'
        });
        if (response.data.code === 0) {
          this.pumpRooms = response.data.data;
          if (!this.selectedLocation && this.pumpRooms.length > 0) {
            this.selectedLocation = this.pumpRooms[0].pump_id.toString();
          }
          
          // 查找当前选中的泵房信息
          const newPumpRoomInfo = this.pumpRooms.find(p => p.pump_id === parseInt(this.selectedLocation));
          
          if (!newPumpRoomInfo) {
            console.error('未找到选中的泵房信息，pump_id:', this.selectedLocation);
            return;
          }
          
          this.pumpRoomInfo = newPumpRoomInfo;
          console.log("泵房信息", this.pumpRoomInfo);
          
          // 更新地图位置
          if (this.map && this.pumpRoomInfo) {
            const { longitude, latitude } = this.pumpRoomInfo;
            console.log("地址", longitude, latitude);
            const newCenter = new AMap.LngLat(longitude, latitude);
            this.map.setCenter(newCenter);
            if (!this.marker) {
              this.marker = new AMap.Marker({
                map: this.map,
                icon: "https://webapi.amap.com/theme/v1.3/markers/n/mark_b.png",
                position: [longitude, latitude]
              });
            } else {
              this.marker.setPosition([longitude, latitude]);
            }
          }
          
          // 确保 pumpRoomInfo 设置后再获取设备，并传递 pump_id
          if (this.pumpRoomInfo && this.pumpRoomInfo.pump_id) {
            await this.fetchDevices(this.pumpRoomInfo.pump_id);
            // 设备获取完成后，重新初始化图表
            this.$nextTick(() => {
              this.initCharts();
            });
          }
        } else {
          console.error('获取泵房信息失败:', response.data.message);
        }
      } catch (error) {
        console.error('Error fetching pump room info:', error);
      }
    },
    // 清理所有 WebSocket 连接和图表实例
    cleanupChartsAndWebSockets() {
      // 关闭所有 WebSocket 连接
      Object.keys(this.wsInstances).forEach(deviceId => {
        if (this.wsInstances[deviceId]) {
          try {
            this.wsInstances[deviceId].close();
          } catch (error) {
            console.error(`关闭 WebSocket 连接失败: ${deviceId}`, error);
          }
          delete this.wsInstances[deviceId];
        }
      });
      
      // 销毁所有图表实例
      Object.keys(this.chartInstances).forEach(deviceId => {
        if (this.chartInstances[deviceId]) {
          try {
            this.chartInstances[deviceId].dispose();
          } catch (error) {
            console.error(`销毁图表实例失败: ${deviceId}`, error);
          }
          delete this.chartInstances[deviceId];
        }
      });
      
      // 清空数据数组
      this.vxData = {};
      this.vyData = {};
      this.vzData = {};
      this.times = {};
      this.noise_data = {};
      this.noise_times = {};
      this.deviceLatestData = {};
      this.deviceHistoryData = {};
      this.device24hHistoryData = {};
      this.use24hHistoryData = {};
      
      // 销毁频率图表实例
      Object.keys(this.frequencyChartInstances).forEach(deviceId => {
        if (this.frequencyChartInstances[deviceId]) {
          try {
            this.frequencyChartInstances[deviceId].dispose();
          } catch (error) {
            console.error(`销毁频率图表实例失败: ${deviceId}`, error);
          }
          delete this.frequencyChartInstances[deviceId];
        }
      });
      
      // 销毁仪表盘图表实例
      Object.keys(this.gaugeChartInstances).forEach(deviceId => {
        if (this.gaugeChartInstances[deviceId]) {
          try {
            this.gaugeChartInstances[deviceId].dispose();
          } catch (error) {
            console.error(`销毁仪表盘图表实例失败: ${deviceId}`, error);
          }
          delete this.gaugeChartInstances[deviceId];
        }
      });
      
      // 销毁历史数据折线图实例
      Object.keys(this.historyChartInstances).forEach(deviceId => {
        if (this.historyChartInstances[deviceId]) {
          try {
            this.historyChartInstances[deviceId].dispose();
          } catch (error) {
            console.error(`销毁历史数据折线图实例失败: ${deviceId}`, error);
          }
          delete this.historyChartInstances[deviceId];
        }
      });
    },
    initCharts() {
      // 清理旧的连接和图表
      this.cleanupChartsAndWebSockets();
      
      this.filteredDevices.forEach(device => {
        // 使用字符串作为统一的 key
        const deviceIdKey = String(device.device_id);
        
        // 初始化数据存储
        if (!this.deviceLatestData[deviceIdKey]) {
          this.$set(this.deviceLatestData, deviceIdKey, null);
        }
        if (!this.deviceHistoryData[deviceIdKey]) {
          this.$set(this.deviceHistoryData, deviceIdKey, []);
        }
        
        // 初始化噪声数据数组（用于历史数据表格）
        if (!this.noise_data[deviceIdKey]) {
          this.noise_data[deviceIdKey] = [];
        }
        if (!this.noise_times[deviceIdKey]) {
          this.noise_times[deviceIdKey] = [];
        }

        // 获取 DOM 元素，确保存在
        this.$nextTick(() => {
          // 初始化频率柱状图
          const freqChartId = `freq-chart-${device.device_id}`;
          const freqChartDom = document.getElementById(freqChartId);
          if (freqChartDom) {
            console.log("初始化频率图表", freqChartId, "设备:", device.device_name);
            const freqChart = echarts.init(freqChartDom);
            this.frequencyChartInstances[device.device_id] = freqChart;
            // 初始化为空图表
            this.renderFrequencyChart(device, freqChart, null);
          } else {
            console.warn(`找不到频率图表 DOM 元素: ${freqChartId}`);
          }
          
          // 初始化仪表盘图表
          const gaugeChartId = `gauge-chart-${device.device_id}`;
          const gaugeChartDom = document.getElementById(gaugeChartId);
          if (gaugeChartDom) {
            console.log("初始化仪表盘图表", gaugeChartId, "设备:", device.device_name);
            const gaugeChart = echarts.init(gaugeChartDom);
            this.gaugeChartInstances[device.device_id] = gaugeChart;
            // 初始化为空图表
            this.renderGaugeChart(device, gaugeChart, null);
          } else {
            console.warn(`找不到仪表盘图表 DOM 元素: ${gaugeChartId}`);
          }
          
          // 初始化历史数据折线图
          const historyChartId = `history-chart-${device.device_id}`;
          const historyChartDom = document.getElementById(historyChartId);
          if (historyChartDom) {
            console.log("初始化历史数据折线图", historyChartId, "设备:", device.device_name);
            const historyChart = echarts.init(historyChartDom);
            this.historyChartInstances[device.device_id] = historyChart;
            // 初始化为空图表
            this.renderHistoryChart(device, historyChart, []);
          } else {
            console.warn(`找不到历史数据折线图 DOM 元素: ${historyChartId}`);
          }
          
          // 查询24小时历史数据
          this.fetch24hHistoryData(device);
          
          // 初始化 WebSocket 连接
          this.initWebSocket(device);
        });
      });
    },
    initWebSocket(device) {
      // 防止重复连接
      if (this.wsInstances[device.device_id]) {
        console.log(`WebSocket 已存在: ${device.device_id}，关闭旧连接`);
        this.wsInstances[device.device_id].close();
      }

      // 检查设备是否有有效的 data_stream_url
      if (!device.data_stream_url) {
        console.error(`设备 ${device.device_id} (${device.device_name}) 没有配置 data_stream_url`);
        return;
      }

      console.log("查看流地址", device.data_stream_url, "设备:", device.device_name);
      
      try {
      const ws = new WebSocket(device.data_stream_url);
      this.wsInstances[device.device_id] = ws; // 存储 WebSocket 连接

      // 使用字符串作为统一的 key
      const deviceIdKey = String(device.device_id);

      // 统一初始化数据存储
      if (!this.noise_data[deviceIdKey]) {
        this.noise_data[deviceIdKey] = [];
        this.noise_times[deviceIdKey] = [];
      }
      if (!this.deviceLatestData[deviceIdKey]) {
        this.$set(this.deviceLatestData, deviceIdKey, null);
      }
      if (!this.deviceHistoryData[deviceIdKey]) {
        this.$set(this.deviceHistoryData, deviceIdKey, []);
      }

      ws.onopen = () => {
        console.log(`WebSocket 连接已打开: ${device.device_id}`);
      };

      ws.onmessage = (event) => {
        try {
          const receivedData = JSON.parse(event.data);
          if (!receivedData) {
            console.warn(`设备 ${device.device_id} 收到无效数据:`, receivedData);
            return;
          }

          // 先验证数据结构
          if (!receivedData.data || typeof receivedData.data["Leq"] === 'undefined') {
            console.warn(`设备 ${device.device_id} (${device.device_name}) 数据格式不正确:`, receivedData);
            return;
          }

          // 统一使用设备对象中的 device_id 作为 key（确保类型一致）
          const deviceIdKey = String(device.device_id);
          
          console.log(`设备 ${device.device_id} (${device.device_name}) 接收到数据:`, receivedData);
          console.log(`接收到的 device_id: ${receivedData.device_id}, 使用的 key: ${deviceIdKey}`);
          console.log(`Leq 值:`, receivedData.data.Leq);

          // 使用 $set 确保响应式更新最新数据（统一使用字符串作为 key）
          this.$set(this.deviceLatestData, deviceIdKey, receivedData);
          console.log(`更新后的最新数据:`, this.deviceLatestData[deviceIdKey]);
          console.log(`实时数据表格应显示:`, this.getLatestDataTable(device.device_id));
          
          // 初始化历史数据数组（如果不存在）
          if (!this.deviceHistoryData[deviceIdKey]) {
            this.$set(this.deviceHistoryData, deviceIdKey, []);
          } 
          
          // 添加到历史数据（最多保存20条）
          const historyItem = {
            time: receivedData.time || new Date().toLocaleTimeString(),
            data: receivedData.data
          };
          const currentHistory = [...(this.deviceHistoryData[deviceIdKey] || [])];
          currentHistory.push(historyItem);
          if (currentHistory.length > 20) {
            currentHistory.shift();
          }
          
          // 使用 $set 强制更新历史数据数组以触发响应式
          this.$set(this.deviceHistoryData, deviceIdKey, currentHistory);
          console.log(`历史数据条数:`, this.deviceHistoryData[deviceIdKey].length);
          console.log(`历史数据表格应显示:`, this.getHistoryDataTable(device.device_id));

          // 使用 nextTick 确保 DOM 更新后再更新图表
          this.$nextTick(() => {
            // 更新频率柱状图
            if (this.frequencyChartInstances[device.device_id]) {
              this.renderFrequencyChart(device, this.frequencyChartInstances[device.device_id], receivedData);
            }
            
            // 更新仪表盘图表
            if (this.gaugeChartInstances[device.device_id]) {
              this.renderGaugeChart(device, this.gaugeChartInstances[device.device_id], receivedData);
            }

            // 更新历史数据折线图（仅在未使用24小时数据时更新）
            const deviceIdKey = String(device.device_id);
            if (!this.use24hHistoryData[deviceIdKey] && this.historyChartInstances[device.device_id]) {
              const historyData = this.getHistoryData(device.device_id);
              this.renderHistoryChart(device, this.historyChartInstances[device.device_id], historyData, false);
            }
            
            // 强制更新视图
            this.$forceUpdate();
          });
        } catch (error) {
          console.error(`设备 ${device.device_id} (${device.device_name}) 解析 WebSocket 数据出错:`, error);
          console.error('原始数据:', event.data);
        }
      };

      ws.onclose = (event) => {
        console.log(`WebSocket 连接关闭: ${device.device_id}`, event);
        delete this.wsInstances[device.device_id]; // 连接关闭时清除
      };

      ws.onerror = (error) => {
        console.error(`WebSocket 发生错误: ${device.device_id} (${device.device_name})`, error);
        console.error(`WebSocket URL: ${device.data_stream_url}`);
      };
      } catch (error) {
        console.error(`创建 WebSocket 连接失败: ${device.device_id} (${device.device_name})`, error);
        console.error(`WebSocket URL: ${device.data_stream_url}`);
      }
    },
    // 渲染图表

      renderChart_noise(chart, dataX,  times, deviceType) {
      let series = [];
      let seriesName = '';
      let yAxisName = '';

  
        seriesName = '噪声大小';
        yAxisName = '噪声大小(dB)';
        series = [
          {
            name: seriesName,
            data: dataX,
            type: 'line'
          }
        ];
     

      const option = {
        title: {
          left: 'center'
        },
        legend: {
          data: series.map(s => s.name)
        },
        xAxis: {
          type: 'category',
          name: '时间',
          nameTextStyle: {
            fontSize: 14
          },
          data: times
        },
        yAxis: {
          type: 'value',
          name: yAxisName,
          nameTextStyle: {
            fontSize: 14
          }
        },
        series: series
      };

      chart.setOption(option);
    },
    renderChart(chart, dataX, dataY = null, dataZ = null, times, deviceType) {
      let series = [];
      let seriesName = '';
      let yAxisName = '';

      if ( deviceType === '麦克风阵列') {
        seriesName = '噪声大小';
        yAxisName = '噪声大小(dB)';
        series = [
          {
            name: seriesName,
            data: dataX,
            type: 'line'
          }
        ];
      } else if (deviceType === '振动传感器') {

        // console.log("具体数值", dataX , dataY ,dataZ)
        seriesName = '振动速度';
        yAxisName = '振动速度';
        series = [
          {
            name: 'VX',
            data: dataX,
            type: 'line'
          },
          {
            name: 'VY',
            data: dataY,
            type: 'line'
          },
          {
            name: 'VZ',
            data: dataZ,
            type: 'line'
          }
        ];
      }

      const option = {
        title: {
          left: 'center'
        },
        legend: {
          data: series.map(s => s.name)
        },
        xAxis: {
          type: 'category',
          name: '时间',
          nameTextStyle: {
            fontSize: 14
          },
          data: times
        },
        yAxis: {
          type: 'value',
          name: yAxisName,
          nameTextStyle: {
            fontSize: 14
          }
        },
        series: series
      };

      chart.setOption(option);
    },
    filterCharts() {
      this.currentPage = 1;
      // 当切换设备类型时，需要重新初始化图表
      this.$nextTick(() => {
        this.initCharts();
      });
    },
    isDeviceVisible(index) {
      const startIndex = (this.currentPage - 1) * this.itemsPerPage;
      const endIndex = startIndex + this.itemsPerPage;
      return index >= startIndex && index < endIndex;
    },
    prevPage() {
      if (this.currentPage > 1) {
        this.currentPage--;
      }
    },
    nextPage() {
      if (this.currentPage < this.totalPages) {
        this.currentPage++;
      }
    },
    handleCurrentChange(page) {
      this.currentPage = page;
      // 翻页后，等待DOM更新，然后调整当前可见设备的图表尺寸
      this.$nextTick(() => {
        // 使用setTimeout确保DOM完全渲染完成
        setTimeout(() => {
          this.resizeVisibleCharts();
        }, 100);
      });
    },
    // 调整当前可见设备的图表尺寸
    resizeVisibleCharts() {
      const startIndex = (this.currentPage - 1) * this.itemsPerPage;
      const endIndex = startIndex + this.itemsPerPage;
      const visibleDevices = this.filteredDevices.slice(startIndex, endIndex);
      
      visibleDevices.forEach(device => {
        const deviceId = device.device_id;
        
        // 调整频率柱状图
        if (this.frequencyChartInstances[deviceId]) {
          try {
            this.frequencyChartInstances[deviceId].resize();
          } catch (error) {
            console.error(`调整频率图表尺寸失败: ${deviceId}`, error);
          }
        }
        
        // 调整仪表盘图表
        if (this.gaugeChartInstances[deviceId]) {
          try {
            this.gaugeChartInstances[deviceId].resize();
          } catch (error) {
            console.error(`调整仪表盘图表尺寸失败: ${deviceId}`, error);
          }
        }
        
        // 调整历史数据折线图
        if (this.historyChartInstances[deviceId]) {
          try {
            this.historyChartInstances[deviceId].resize();
          } catch (error) {
            console.error(`调整历史数据折线图尺寸失败: ${deviceId}`, error);
          }
        }
      });
    },
    set_location() {
      return this.devices;
    },
    handleClick_show() {
      // 此处的 show_select 未定义，需要补充相应逻辑或删除
    },
    // 获取最新数据用于实时数据表格
    getLatestData(deviceId) {
      // 确保访问响应式数据，尝试字符串和数字两种 key
      const key1 = String(deviceId);
      const key2 = Number(deviceId);
      
      if (this.deviceLatestData && (this.deviceLatestData[key1] || this.deviceLatestData[key2])) {
        return this.deviceLatestData[key1] || this.deviceLatestData[key2];
      }
      return null;
    },
    // 格式化最新数据为表格数据（已弃用，现使用仪表盘）
    getLatestDataTable(deviceId) {
      // 确保访问响应式数据，尝试字符串和数字两种 key
      const latest = this.getLatestData(deviceId);
      
      if (!latest || !latest.data) {
        return [];
      }

      const device = this.devices.find(d => d.device_id === deviceId);
      if (!device) {
        console.warn(`未找到设备 ID: ${deviceId}`);
        return [];
      }

      const tableData = [];
      const data = latest.data;

      // 添加主要 Leq 值，根据设备类型显示不同标签
      if (typeof data.Leq !== 'undefined' && data.Leq !== null) {
        const mainLabel = device.device_type === '麦克风阵列' ? 'Leq (总噪声)' : 'Leq (总振动)';
        tableData.push({
          label: mainLabel,
          value: data.Leq,
          isMain: true
        });
      }

      // 根据设备类型添加不同频率值
      if (device.device_type === '麦克风阵列') {
        const frequencies = [
          { key: 'Leq31', label: 'Leq31 (31Hz)' },
          { key: 'Leq62', label: 'Leq62 (62Hz)' },
          { key: 'Leq125', label: 'Leq125 (125Hz)' },
          { key: 'Leq250', label: 'Leq250 (250Hz)' },
          { key: 'Leq500', label: 'Leq500 (500Hz)' },
          { key: 'Leq1000', label: 'Leq1000 (1kHz)' },
          { key: 'Leq2000', label: 'Leq2000 (2kHz)' },
          { key: 'Leq4000', label: 'Leq4000 (4kHz)' }
        ];
        frequencies.forEach(freq => {
          if (typeof data[freq.key] !== 'undefined' && data[freq.key] !== null) {
            tableData.push({
              label: freq.label,
              value: data[freq.key],
              isMain: false
            });
          }
        });
      } else if (device.device_type === '振动传感器') {
        const frequencies = [
          { key: 'Leq20', label: 'Leq20 (20Hz)' },
          { key: 'Leq50', label: 'Leq50 (50Hz)' },
          { key: 'Leq200', label: 'Leq200 (200Hz)' },
          { key: 'Leq500', label: 'Leq500 (500Hz)' }
        ];
        frequencies.forEach(freq => {
          if (typeof data[freq.key] !== 'undefined' && data[freq.key] !== null) {
            tableData.push({
              label: freq.label,
              value: data[freq.key],
              isMain: false
            });
          }
        });
      }

      return tableData;
    },
    // 获取历史数据
    getHistoryData(deviceId) {
      // 确保访问响应式数据，尝试字符串和数字两种 key
      const key1 = String(deviceId);
      const key2 = Number(deviceId);
      
      if (this.deviceHistoryData && (this.deviceHistoryData[key1] || this.deviceHistoryData[key2])) {
        return this.deviceHistoryData[key1] || this.deviceHistoryData[key2];
      }
      return [];
    },
    // 格式化历史数据为表格数据
    getHistoryDataTable(deviceId) {
      // 确保访问响应式数据
      const history = this.deviceHistoryData && this.deviceHistoryData[deviceId] ? this.deviceHistoryData[deviceId] : [];
      
      if (!Array.isArray(history) || history.length === 0) {
        return [];
      }
      
      return history.map(item => ({
        time: item.time || 'N/A',
        value: item.data && typeof item.data.Leq !== 'undefined' && item.data.Leq !== null ? item.data.Leq : 'N/A'
      })).reverse(); // 最新数据在前
    },
    // 渲染频率柱状图
    renderFrequencyChart(device, chart, data) {
      if (!data || !data.data) {
        // 显示空图表
        chart.setOption({
          title: {
            text: '等待数据中...',
            left: 'center',
            top: 'middle',
            textStyle: {
              color: '#909399',
              fontSize: 16
            }
          }
        });
        return;
      }

      const deviceData = data.data;
      let categories = [];
      let values = [];

      // 定义柔和的渐变色数组（从低频率到高频率，颜色从蓝到紫）
      const softColors = [
        { offset: 0, color: '#A8D5E2' },   // 浅蓝色
        { offset: 0.2, color: '#B8E0D2' }, // 浅青绿色
        { offset: 0.4, color: '#D6EADF' }, // 浅绿色
        { offset: 0.6, color: '#E8D5C4' }, // 浅米色
        { offset: 0.8, color: '#F1C0E8' }, // 浅粉色
        { offset: 1, color: '#CFBAF0' }   // 浅紫色
      ];

      if (device.device_type === '麦克风阵列') {
        // 麦克风阵列频率：Leq31, Leq62, Leq125, Leq250, Leq500, Leq1000, Leq2000, Leq4000
        const frequencyMap = {
          'Leq31': '31Hz',
          'Leq62': '62Hz',
          'Leq125': '125Hz',
          'Leq250': '250Hz',
          'Leq500': '500Hz',
          'Leq1000': '1kHz',
          'Leq2000': '2kHz',
          'Leq4000': '4kHz'
        };
        
        Object.keys(frequencyMap).forEach(key => {
          if (typeof deviceData[key] !== 'undefined') {
            categories.push(frequencyMap[key]);
            values.push(deviceData[key]);
          }
        });
      } else if (device.device_type === '振动传感器') {
        // 振动传感器频率：Leq20, Leq50, Leq200, Leq500
        const frequencyMap = {
          'Leq20': '20Hz',
          'Leq50': '50Hz',
          'Leq200': '200Hz',
          'Leq500': '500Hz'
        };
        
        Object.keys(frequencyMap).forEach(key => {
          if (typeof deviceData[key] !== 'undefined') {
            categories.push(frequencyMap[key]);
            values.push(deviceData[key]);
          }
        });
      }

      // 为每个柱子生成不同的柔和渐变色
      const self = this;
      const barData = values.map((value, index) => {
        const colorIndex = values.length > 1 ? index / (values.length - 1) : 0; // 计算颜色索引（0-1之间）
        // 根据索引在渐变色数组中选择颜色
        let selectedColor;
        if (colorIndex <= 0) {
          selectedColor = softColors[0].color;
        } else if (colorIndex >= 1) {
          selectedColor = softColors[softColors.length - 1].color;
        } else {
          const segmentIndex = Math.floor(colorIndex * (softColors.length - 1));
          const segmentRatio = (colorIndex * (softColors.length - 1)) - segmentIndex;
          const startColor = softColors[segmentIndex].color;
          const endColor = softColors[segmentIndex + 1].color;
          selectedColor = self.interpolateColor(startColor, endColor, segmentRatio);
        }
        
        // 创建渐变色（从浅到深）
        return {
          value: value,
          itemStyle: {
            color: {
              type: 'linear',
              x: 0,
              y: 0,
              x2: 0,
              y2: 1,
              colorStops: [
                { offset: 0, color: selectedColor },
                { offset: 1, color: self.darkenColor(selectedColor, 0.2) } // 底部稍暗
              ]
            },
            borderRadius: [4, 4, 0, 0] // 顶部圆角
          }
        };
      });

      const option = {
        title: {
          text: '频率分布',
          left: 'center',
          textStyle: {
            fontSize: 14
          }
        },
        tooltip: {
          trigger: 'axis',
          axisPointer: {
            type: 'shadow'
          }
        },
        xAxis: {
          type: 'category',
          data: categories,
          axisLabel: {
            rotate: 45,
            fontSize: 10
          }
        },
        yAxis: {
          type: 'value',
          name: device.device_type === '麦克风阵列' ? '噪声值(dB)' : '振动值',
          nameTextStyle: {
            fontSize: 12
          }
        },
        series: [
          {
            name: '频率值',
            type: 'bar',
            data: barData,
            barWidth: '60%',
            label: {
              show: true,
              position: 'top',
              fontSize: 10,
              color: '#666'
            },
            emphasis: {
              itemStyle: {
                shadowBlur: 10,
                shadowColor: 'rgba(0, 0, 0, 0.3)'
              }
            }
          }
        ]
      };

      chart.setOption(option);
    },
    // 渲染仪表盘图表（实时 Leq 值）- 汽车仪表盘风格
    renderGaugeChart(device, chart, data) {
      let leqValue = 0;
      let maxValue = 100;
      let unit = 'dB';
      
      // 根据设备类型设置最大值和单位
      if (device.device_type === '麦克风阵列') {
        maxValue = 100; // 噪声通常范围 0-100 dB
        unit = 'dB';
      } else if (device.device_type === '振动传感器') {
        maxValue = 100; // 振动值范围可根据实际情况调整
        unit = 'dB';
      }
      
      if (data && data.data && typeof data.data.Leq !== 'undefined' && data.data.Leq !== null) {
        leqValue = parseFloat(data.data.Leq);
      } else {
        // 如果没有数据，显示空状态
        chart.setOption({
          title: {
            text: '等待数据中...',
            left: 'center',
            top: 'middle',
            textStyle: {
              color: '#909399',
              fontSize: 16
            }
          }
        });
        return;
      }
      
      // 根据 Leq 值设置颜色分段（绿色：正常，黄色：警告，红色：危险）
      // 0-60%: 绿色，60-80%: 黄色，80-100%: 红色
      const colorStops = [];
      const ratio = leqValue / maxValue;
      if (ratio <= 0.6) {
        colorStops.push([ratio, '#67C23A']); // 绿色
        colorStops.push([0.6, '#67C23A']);
        colorStops.push([0.6, '#E6A23C']); // 黄色
        colorStops.push([0.8, '#E6A23C']);
        colorStops.push([0.8, '#F56C6C']); // 红色
        colorStops.push([1, '#F56C6C']);
      } else if (ratio <= 0.8) {
        colorStops.push([0.6, '#67C23A']);
        colorStops.push([ratio, '#E6A23C']); // 当前值位置
        colorStops.push([ratio, '#E6A23C']);
        colorStops.push([0.8, '#E6A23C']);
        colorStops.push([0.8, '#F56C6C']);
        colorStops.push([1, '#F56C6C']);
      } else {
        colorStops.push([0.6, '#67C23A']);
        colorStops.push([0.8, '#E6A23C']);
        colorStops.push([ratio, '#F56C6C']); // 当前值位置
        colorStops.push([1, '#F56C6C']);
      }
      
      // 根据当前值确定指针颜色
      let pointerColor = '#67C23A';
      if (ratio > 0.8) {
        pointerColor = '#F56C6C';
      } else if (ratio > 0.6) {
        pointerColor = '#E6A23C';
      }
      
      const option = {
        backgroundColor: 'transparent',
        series: [
          {
            name: 'Leq',
            type: 'gauge',
            radius: '70%',
            startAngle: 210,
            endAngle: -30,
            min: 0,
            max: maxValue,
            splitNumber: 10,
            clockwise: true,
            center: ['50%', '55%'],
            itemStyle: {
              color: pointerColor,
              shadowColor: 'rgba(0, 138, 255, 0.45)',
              shadowBlur: 10,
              shadowOffsetX: 2,
              shadowOffsetY: 2
            },
            progress: {
              show: true,
              overlap: false,
              roundCap: true,
              clip: false,
              itemStyle: {
                borderWidth: 2,
                borderColor: '#fff'
              }
            },
            axisLine: {
              lineStyle: {
                width: 20,
                color: colorStops,
                shadowBlur: 5,
                shadowColor: 'rgba(0, 0, 0, 0.2)'
              }
            },
            splitLine: {
              show: true,
              length: 8,
              distance: -35,
              lineStyle: {
                width: 1.5,
                color: '#999'
              }
            },
            axisTick: {
              show: true,
              splitNumber: 5,
              length: 4,
              distance: -38,
              lineStyle: {
                width: 1,
                color: '#999'
              }
            },
            axisLabel: {
              show: true,
              distance: -10,
              color: '#666',
              fontSize: 9,
              fontWeight: 'bold'
            },
            pointer: {
              icon: 'path://M12.8,0.7l12,40.1H0.7L12.8,0.7z',
              length: '50%',
              width: 6,
              offsetCenter: [0, '-5%'],
              itemStyle: {
                color: pointerColor,
                shadowColor: 'rgba(0, 0, 0, 0.5)',
                shadowBlur: 8,
                shadowOffsetX: 2,
                shadowOffsetY: 2
              }
            },
            title: {
              offsetCenter: [0, '75%'],
              fontSize: 14,
              fontWeight: 'bold',
              color: '#333'
            },
            detail: {
              valueAnimation: true,
              width: '55%',
              lineHeight: 32,
              borderRadius: 8,
              offsetCenter: [0, '35%'],
              fontSize: 32,
              fontWeight: 'bolder',
              formatter: function(value) {
                return '{value|' + value.toFixed(1) + '}\n{unit|' + unit + '}';
              },
              rich: {
                value: {
                  fontSize: 36,
                  fontWeight: 'bolder',
                  color: pointerColor,
                  textShadowColor: 'rgba(0, 0, 0, 0.3)',
                  textShadowBlur: 5,
                  textShadowOffsetX: 2,
                  textShadowOffsetY: 2
                },
                unit: {
                  fontSize: 18,
                  color: '#666',
                  padding: [5, 0, 0, 0]
                }
              },
              backgroundColor: 'rgba(255, 255, 255, 0.8)',
              borderColor: '#ccc',
              borderWidth: 1,
              padding: [6, 12]
            },
            data: [
              {
                value: leqValue,
                name: device.device_type === '麦克风阵列' ? '噪声值' : '振动值'
              }
            ]
          }
        ]
      };
      
      chart.setOption(option, true); // true 表示不合并，完全替换
    },
    // 渲染历史数据折线图（Leq 趋势）
    renderHistoryChart(device, chart, historyData, is24hData = false) {
      if (!Array.isArray(historyData) || historyData.length === 0) {
        // 显示空图表
        chart.setOption({
          title: {
            text: '暂无历史数据',
            left: 'center',
            top: 'middle',
            textStyle: {
              color: '#909399',
              fontSize: 16
            }
          }
        });
        return;
      }
      
      // 提取时间和 Leq 值，反转顺序使最新数据在左边（从右到左显示）
      // 历史数据原始顺序：[旧, ..., 新]，反转后：[新, ..., 旧]，配合 xAxis.inverse 实现从右到左
      const times = historyData.slice().reverse().map(item => {
        const timeStr = item.time || '';
        // 处理不同的时间格式
        if (timeStr.includes('T')) {
          // RFC3339格式：2024-01-01T12:00:00Z
          const dateTime = timeStr.replace('Z', '').split('T');
          if (dateTime.length > 1) {
            return dateTime[1].split('.')[0]; // 取时间部分，去掉毫秒
          }
          return timeStr;
        } else if (timeStr.includes(' ')) {
          // 如果时间格式是 "YYYY-MM-DD HH:mm:ss"，只取时间部分
          return timeStr.split(' ')[1] || timeStr;
        }
        return timeStr;
      });
      
      const leqValues = historyData.slice().reverse().map(item => {
        if (is24hData) {
          // 24小时数据格式：{ time, Leq }
          return typeof item.Leq !== 'undefined' && item.Leq !== null 
            ? parseFloat(item.Leq) 
            : 0;
        } else {
          // 实时数据格式：{ time, data: { Leq } }
          return item.data && typeof item.data.Leq !== 'undefined' && item.data.Leq !== null 
            ? parseFloat(item.data.Leq) 
            : 0;
        }
      });
      
      // 计算平均值和最大值用于参考线
      const avgValue = leqValues.length > 0 
        ? (leqValues.reduce((a, b) => a + b, 0) / leqValues.length).toFixed(2)
        : 0;
      const maxValue = Math.max(...leqValues, 0);
      const minValue = Math.min(...leqValues, 0);
      
      const option = {
        title: {
          text: 'Leq 趋势',
          left: 'center',
          textStyle: {
            fontSize: 14
          }
        },
        tooltip: {
          trigger: 'axis',
          formatter: function(params) {
            let result = params[0].axisValue + '<br/>';
            params.forEach(function(item) {
              result += item.marker + item.seriesName + ': ' + item.value + ' dB<br/>';
            });
            return result;
          }
        },
        legend: {
          data: ['Leq值'],
          top: 30
        },
        grid: {
          left: '3%',
          right: '4%',
          bottom: '3%',
          top: '15%',
          containLabel: true
        },
        xAxis: {
          type: 'category',
          boundaryGap: false,
          data: times,
          inverse: true, // 反转 x 轴，配合反转的数据实现从右到左显示（最新在右边）
          axisLabel: {
            rotate: 45,
            fontSize: 10
          }
        },
        yAxis: {
          type: 'value',
          name: 'Leq (dB)',
          nameLocation: 'middle',
          nameGap: 50,
          nameTextStyle: {
            fontSize: 12
          },
          min: function(value) {
            return Math.max(0, Math.floor(value.min - 5));
          },
          max: function(value) {
            return Math.ceil(value.max + 5);
          }
        },
        series: [
          {
            name: 'Leq值',
            type: 'line',
            smooth: true,
            symbol: 'circle',
            symbolSize: 6,
            lineStyle: {
              width: 2,
              color: '#409EFF'
            },
            itemStyle: {
              color: '#409EFF',
              borderWidth: 2,
              borderColor: '#fff'
            },
            areaStyle: {
              color: {
                type: 'linear',
                x: 0,
                y: 0,
                x2: 0,
                y2: 1,
                colorStops: [
                  { offset: 0, color: 'rgba(64, 158, 255, 0.3)' },
                  { offset: 1, color: 'rgba(64, 158, 255, 0.1)' }
                ]
              }
            },
            data: leqValues,
            markLine: {
              silent: true,
              lineStyle: {
                color: '#999',
                type: 'dashed'
              },
              data: [
                {
                  yAxis: avgValue,
                  name: '平均值',
                  label: {
                    formatter: '平均值: ' + avgValue
                  }
                }
              ]
            },
            markPoint: {
              data: [
                { type: 'max', name: '最大值' },
                { type: 'min', name: '最小值' }
              ]
            }
          }
        ]
      };
      
      chart.setOption(option);
    },
    // 初始化噪声超阈值统计图表
    initThresholdOverviewChart() {
      const chartDom = document.getElementById('threshold-overview-chart');
      if (!chartDom) {
        console.warn('找不到噪声超阈值图表 DOM 元素');
        return;
      }
      this.thresholdOverviewChart = echarts.init(chartDom);
      this.renderThresholdOverviewChart();
      // 监听窗口大小变化，自动调整图表尺寸
      window.addEventListener('resize', this.handleThresholdChartResize);
    },
    // 处理图表窗口大小变化
    handleThresholdChartResize() {
      if (this.thresholdOverviewChart) {
        this.thresholdOverviewChart.resize();
      }
    },
    // 渲染噪声超阈值统计图表
    renderThresholdOverviewChart() {
      if (!this.thresholdOverviewChart) {
        return;
      }
      
      const data = this.thresholdOverData;
      const total = data.normal + data.warning + data.exceed;
      
      const option = {
        title: {
          text: '噪声超阈值统计',
          left: 'center',
          top: '5%',
          textStyle: {
            fontSize: 14,
            fontWeight: 'bold'
          }
        },
        tooltip: {
          trigger: 'item',
          formatter: function(params) {
            return params.name + '<br/>' + 
                   params.marker + params.seriesName + ': ' + params.value + ' 次' + '<br/>' +
                   '占比: ' + params.percent + '%';
          }
        },
        legend: {
          orient: 'horizontal',
          bottom: '2%',
          left: 'center',
          itemWidth: 14,
          itemHeight: 14,
          textStyle: {
            fontSize: 12
          }
        },
        series: [
          {
            name: '设备数量',
            type: 'pie',
            radius: ['30%', '55%'],
            center: ['50%', '55%'],
            avoidLabelOverlap: false,
            itemStyle: {
              borderRadius: 8,
              borderColor: '#fff',
              borderWidth: 2
            },
            label: {
              show: true,
              formatter: function(params) {
                return params.name + '\n' + params.value + '次';
              },
              fontSize: 12,
              fontWeight: 'bold'
            },
            emphasis: {
              label: {
                show: true,
                fontSize: 14,
                fontWeight: 'bold'
              },
              itemStyle: {
                shadowBlur: 10,
                shadowOffsetX: 0,
                shadowColor: 'rgba(0, 0, 0, 0.5)'
              }
            },
            data: [
              {
                value: data.normal,
                name: '正常',
                itemStyle: {
                  color: '#67C23A'
                }
              },
              {
                value: data.warning,
                name: '警告',
                itemStyle: {
                  color: '#E6A23C'
                }
              },
              {
                value: data.exceed,
                name: '超过阈值',
                itemStyle: {
                  color: '#F56C6C'
                }
              }
            ]
          }
        ]
      };
      
      this.thresholdOverviewChart.setOption(option);
    }
  }
};
</script>

<style scoped>
@import "../common_css/variables.css";
@import "../common_css/common.css";

.live-monitor-container {
  width: 100%;
  height: 100%;
  background-color: var(--bg-tertiary);
  padding: var(--spacing-md);
  box-sizing: border-box;
}

.main-container {
  height: 100%;
  gap: var(--spacing-md);
}

.left-aside {
  width: 320px !important;
  height: 100%;
}

.left-card {
  height: 100%;
  overflow-y: auto;
}

.card-section {
  margin-bottom: var(--spacing-lg);
}

.card-section:last-child {
  margin-bottom: 0;
}

.section-title {
  font-size: var(--font-size-h3);
  font-weight: 600;
  color: var(--text-primary);
  margin: 0 0 var(--spacing-md) 0;
  padding-bottom: var(--spacing-sm);
  border-bottom: 2px solid var(--primary-color);
}

.location-form {
  margin-top: var(--spacing-md);
}

.form-item-custom {
  margin-bottom: 0;
}

.form-item-custom :deep(.el-form-item__label) {
  font-size: var(--font-size-base);
  color: var(--text-regular);
  font-weight: 500;
  width: 90px !important;
}

.full-width-select {
  width: 100%;
}

.info-table {
  width: 100%;
  margin-top: var(--spacing-md);
}

.info-table :deep(.el-table__header) {
  background-color: var(--bg-secondary);
}

.stats-row {
  margin-top: var(--spacing-md);
}

.stat-card {
  text-align: center;
  padding: var(--spacing-md);
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: var(--border-radius-large);
  color: white;
  transition: var(--transition-base);
  cursor: pointer;
}

.stat-card:hover {
  transform: translateY(-2px);
  box-shadow: var(--box-shadow-base);
}

.stat-card:nth-child(2) {
  background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
}

.stat-card:nth-child(3) {
  background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
}

.stat-value {
  font-size: var(--font-size-extra-large);
  font-weight: bold;
  margin-bottom: var(--spacing-xs);
}

.stat-label {
  font-size: var(--font-size-small);
  opacity: 0.9;
}

.threshold-chart-container {
  width: 100%;
  height: 250px;
  margin-top: var(--spacing-md);
}

.map-container {
  width: 100%;
  height: 300px;
  margin-top: var(--spacing-md);
  border-radius: var(--border-radius-base);
  overflow: hidden;
  border: 1px solid var(--border-light);
}

.amap-container {
  width: 100%;
  height: 100%;
}

.right-main {
  flex: 1;
  padding: 0;
  overflow-y: auto;
}

.right-card {
  height: 100%;
  display: flex;
  flex-direction: column;
}

.filter-section {
  margin-bottom: var(--spacing-md);
  padding-bottom: var(--spacing-md);
  border-bottom: 1px solid var(--border-lighter);
}

.filter-form :deep(.el-form-item) {
  margin-bottom: 0;
}

.filter-form :deep(.el-form-item__label) {
  font-size: var(--font-size-base);
  color: var(--text-regular);
  font-weight: 500;
}

.device-type-select {
  width: 200px;
}

.device-list {
  flex: 1;
  overflow-y: auto;
}

.device-card {
  margin-bottom: var(--spacing-lg);
}

.device-card:last-child {
  margin-bottom: 0;
}

.device-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.device-name {
  font-size: var(--font-size-h3);
  font-weight: 600;
  color: var(--text-primary);
}

.chart-row {
  margin: 0;
}

.chart-card {
  height: 100%;
}

.chart-header {
  font-size: var(--font-size-base);
  font-weight: 600;
  color: var(--text-primary);
}

.chart-container {
  width: 100%;
  height: 400px;
  min-height: 400px;
}

.pagination-wrapper {
  margin-top: var(--spacing-lg);
  padding-top: var(--spacing-md);
  border-top: 1px solid var(--border-lighter);
  display: flex;
  justify-content: center;
}

.device-pagination {
  margin: 0;
}

/* 响应式设计 */
@media (max-width: 1600px) {
  .left-aside {
    width: 280px !important;
  }
  
  .chart-container {
    height: 350px;
    min-height: 350px;
  }
}
</style>