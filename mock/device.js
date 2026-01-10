const Mock = require('mockjs')

module.exports = [
  
  {
    url: 'vue-element-admin/device/device1',
    type: 'get',
    response: config => {
      const { deviceId } = config.body
      return {
        code: 200,
        "counts": 5,  //设备总数
        "data": [
          {
            "deviceId": "syq-001",  //设备编号
            "deviceName": "拾音器001",  //设备名称
            "deviceType": 1,  //设备类型：1:拾音器  2:振动传感器  3:传输终端
            "alarmMin": 12.0,  //警报低限
            "alarmMax": 35.0,  //警报高限
            "terminalId": "t-001"  //连接在哪个终端上
          },
          {
            "deviceId": "zd-001",
            "deviceName": "振动传感器001",
            "deviceType": 2,
            "alarmMin": 17.0,
            "alarmMax": 74.0,
            "terminalId": "t-001"
          },
          {
            "deviceId": "t-001",
            "deviceName": "终端机001",
            "deviceType": 3,
            "alarmMin": null,
            "alarmMax": null,
            "terminalId": ""
          },
          {
            "deviceId": "syq-002",
            "deviceName": "拾音器02",
            "deviceType": 1,
            "alarmMin": 10.0,
            "alarmMax": 70.0,
            "terminalId": "t-001"
          },
          {
            "deviceId": "zd-002",
            "deviceName": "振动传感器02",
            "deviceType": 2,
            "alarmMin": 10.0,
            "alarmMax": 70.0,
            "terminalId": "t-002"
          }
        ]
      }
    }
  },

]