import Vue from 'vue'
import App from './App.vue'
import router from './router'
import axios from 'axios';
import ElementUI from 'element-ui';
import './assets/css/theme-green/index.css'
import "./assets/css/theme-green/color-green.css"
import './assets/css/icon.css';
import 'font-awesome/css/font-awesome.min.css'
import "babel-polyfill";
import store from './store'
import less from 'less'
import VueAMap from 'vue-amap';
import $ from 'jquery';
Vue.use(VueAMap);
window._AMapSecurityConfig = {
    securityJsCode:'3e29d6d4d7646539ed3fb079a5701189',
}
VueAMap.initAMapApiLoader({
    //修改下面的key值
    key: '2ec17bbe2599cc79b7859c91828b5b9b',
    plugin: [
        'AMap.Geolocation',  //定位空间，用来获取和展示用户主机所在的经纬度位置
        ' AMap.Autocomplete ',  //输入提示插件
        ' AMap.PlaceSearch ', //POI搜索插件
        ' AMap.Scale ',   //右下角缩略图插件，比例尺
        ' AMap.OverView ', //地图鹰眼插件
        ' AMap.ToolBar ',  //地图工具条
        ' AMap.MapType ',  //类别切换空间，实现默认图层与卫星图，实施交通层之间切换的控制
        ' AMap.PolyEditor ', //编辑 折线多边形
        ' AMap.CircleEditor ',
        "AMap.Geocoder"     //地图编码
      ],    // 默认高德 sdk 版本为 1.4.4
    v: '1.4.4'
});
Vue.config.productionTip = false;

Vue.config.silent = true //屏蔽  vue warning

import * as echarts from 'echarts';
Vue.prototype.$echarts = function (el) {
    return echarts.init(el, null, {
        renderer: 'svg'
    })
}
Vue.$httpRequestList = [];
Vue.prototype.$http = axios

Vue.use(axios)
Vue.use(less)

Vue.config.productionTip = false

Vue.use(ElementUI, {
    size: 'small'
});

import { baseUrl } from './api/url';
axios.defaults.baseURL = baseUrl;

Vue.prototype.$axios = axios;
const isaxios=true;
Vue.prototype.$isaxios=isaxios;



new Vue({
    router,
    store,
    render: h => h(App)
}).$mount('#app')

