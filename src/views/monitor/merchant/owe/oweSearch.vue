<template slot-scope="scope">
  <div class="merchant_view_box">
    <!-- 页首导航 -->
    <el-breadcrumb separator-class="el-icon-arrow-right">
      <el-breadcrumb-item :to="{ path: '/monitor' }">首页</el-breadcrumb-item>
      <el-breadcrumb-item>收费管理</el-breadcrumb-item>
      <el-breadcrumb-item>欠费管理</el-breadcrumb-item>
      <el-breadcrumb-item>欠费查询</el-breadcrumb-item>
    </el-breadcrumb>
    <!-- 卡片视图 -->
    <el-container>
      <el-header></el-header>
      <el-container>
        <el-main>
          <el-form ref="userForm" :model="userForm" label-width="auto">
            <el-descriptions class="margin-top" title="用户欠费查询" :column="3" :size="size" border>
              <template slot="extra">
                <el-button type="primary" size="small" @click="queryOweList()">查询</el-button>
              </template>
              <el-descriptions-item>
                <template slot="label">
                  <i class="el-icon-user"></i>
                  用户号
                </template>
                <el-input placeholder="请输入用户编号"></el-input>
              </el-descriptions-item>
              <el-descriptions-item>
                <template slot="label">
                  <i class="el-icon-mobile-phone"></i>
                  用户名称
                </template>
                <el-input placeholder="手机号"></el-input>
              </el-descriptions-item>
              <el-descriptions-item>
                <template slot="label">
                  <i class="el-icon-location-outline"></i>
                  水表编号
                </template>
                <el-input placeholder="请输入用户编号"></el-input>
              </el-descriptions-item>
              <el-descriptions-item>
                <template slot="label">
                  <i class="el-icon-tickets"></i>
                  联系方式
                </template>
                <el-input placeholder="请输入用户编号"></el-input>
              </el-descriptions-item>
              <el-descriptions-item>
                <template slot="label">
                  <i class="el-icon-office-building"></i>
                  联系地址
                </template>
                <el-input placeholder="请输入用户编号"></el-input>
              </el-descriptions-item>

            </el-descriptions>
            <el-table :data="oweInfos" style="width: auto" border stripe>
              <el-table-column prop="yearSum" label="年度用水总量"> </el-table-column>
              <el-table-column prop="nowSum" label="本次用水量"></el-table-column>
              <el-table-column prop="gradientBalance" label="梯度用水额度"></el-table-column>
              <el-table-column prop="lastReadNum" label="上次抄数"></el-table-column>
              <el-table-column prop="thisReadNum" label="本次抄数"> </el-table-column>
              <el-table-column prop="lastReadTime" label="上次抄数时间"></el-table-column>
              <el-table-column prop="thisReadTime" label="本次抄数时间"></el-table-column>
              <el-table-column prop="oweAmt" label="欠费金额"></el-table-column>
              <el-table-column prop="owedate" label="欠费天数"></el-table-column>
              <el-table-column prop="owefee" label="滞纳金"></el-table-column>
            </el-table>
          </el-form>
        </el-main>
        <el-aside width="600px"></el-aside>
      </el-container>
    </el-container>


    <el-dialog title="地图定位" :visible.sync="showLocation" width="1000px" append-to-body>
      <mymap v-on:listenToMap="showMapInformation"></mymap>
      <div slot="footer" class="dialog-footer">
        <el-button type="primary" @click="editLocationDialogClosed()">确定</el-button>
        <!-- <el-button type="primary" v-on:click="editLocationDialogClosed2()">确定</el-button> -->
        <el-button @click="showLocation = false">取消</el-button>
      </div>
    </el-dialog>
  </div>
</template>

<script>
import mymap from "../myMap.vue";
export default {
  name: "attractions",
  components: {
    mymap,
  },
  data() {
    const self = this;
    var checkEmail = (rule, value, cb) => {
      // 验证邮箱的正则表达式
      const regEmail = /^([a-zA-Z0-9_-])+@([a-zA-Z0-9_-])+(\.[a-zA-Z0-9_-])+/;
      if (regEmail.test(value)) {
        // 合法的邮箱
        return cb();
      }
      cb(new Error("请输入合法的邮箱"));
    };

    //验证手机号的规则;
    var checkMobile = (rule, value, cb) => {
      // 验证手机号的正则表达式
      const regMobile =
        /^(0|86|17951)?(13[0-9]|15[012356789]|17[678]|18[0-9]|14[57])[0-9]{8}$/;
      if (regMobile.test(value)) {
        return cb();
      }
      cb(new Error("请输入合法的手机号"));
    };
    return {
      showLocation: false,
      locationInput: "test",
      eventList: [
        {
          event: "change",
          eventName: "changeName",
        },
        {
          event: "change",
          eventName: "changeName",
        },
      ],

      //用水类型
      usedTypes: [
        {
          label: "住宅用水",
          value: "00",
        },
        {
          label: "企业用水",
          value: "01",
        },
        {
          label: "冻结",
          value: "02",
        },
      ],
      //用水性质
      usedProps: [
        {
          label: "民用",
          value: "00",
        },
        {
          label: "商用",
          value: "01",
        },
      ],
      //水表类型
      wMeterTypes: [
        {
          label: "A类水表",
          value: "00",
        },
        {
          label: "B类水表",
          value: "01",
        },
      ],
      //水表性质
      wMeterProps: [
        {
          label: "民用",
          value: "00",
        },
        {
          label: "企业用",
          value: "01",
        },
      ],
      //status
      statuss: [
        {
          label: "失效",
          value: "00",
        },
        {
          label: "有效",
          value: "01",
        },
        {
          label: "冻结",
          value: "02",
        },
      ],
      options: [
        {
          label: "失效",
          value: 0,
        },
        {
          label: "有效",
          value: 1,
        },
        {
          label: "冻结",
          value: 2,
        },
      ],
      //付费方式
      payTypes: [
        {
          label: "营业网点",
          value: "00",
        },
        {
          label: "网上银行",
          value: "01",
        },
        {
          label: "第三方收付机构",
          value: "02",
        },
      ],
      //开账方式
      accountTypes: [
        {
          label: "开账方式A",
          value: "00",
        },
        {
          label: "开账方式B",
          value: "01",
        },
        {
          label: "开账方式C",
          value: "02",
        },
      ],
      idTypes: [
        {
          label: "居民身份证",
          value: "01",
        },
        {
          label: "军官证",
          value: "02",
        },
        {
          label: "港澳通行证",
          value: "03",
        },
        {
          label: "护照",
          value: "04",
        },
      ],
      usedTypes: [
        {
          label: "住宅用水",
          value: "01",
        },
        {
          label: "工业用水",
          value: "02",
        },
      ],
      isSimpleBoolean: [
        {
          label: "是",
          value: true,
        },
        {
          label: "否",
          value: false,
        },
      ],
      userForm: [{}],
      queryInfo: {
        connectId: "",
        connectAddr: "",
        userId: "",
        username: "",
        pagenum: 1, //当前的页数
        pagesize: 10, //每页的数量
        pagecount: 1, //
      },
      editDisable: false,
      dialogTitle: "提示框",
      oweInfos: [], //分页后数据
      oweInfos_demo: [
        //假数据
        {
          yearSum: 152,
          nowSum: 52,
          gradientBalance: 23,
          lastReadNum: 462,
          thisReadNum: 514,
          lastReadTime: "2023-07-11 12:23:00",
          thisReadTime: "2023-09-11 12:23:00",
          oweAmt: "55.30",
          owedate: "1",
          owefee: "3",
        },
        {
          yearSum: 100,
          nowSum: 34,
          gradientBalance: 23,
          lastReadNum: 428,
          thisReadNum: 462,
          lastReadTime: "2023-05-11 12:23:00",
          thisReadTime: "2023-07-11 12:23:00",
          oweAmt: "23.30",
          owedate: "70",
          owefee: "3",
        },
        
      ],
      editDialogVisible: false,
      editConnectForm: {},
      editConnectFormRules: {
        //校验规则编写
        email: [
          { requested: true, message: "请输入邮箱", trigger: "blur" },
          { validator: checkEmail, trigger: "blur" },
        ],
        mobile: [
          { requested: true, message: "请输入手机号", trigger: "blur" },
          { validator: checkMobile, trigger: "blur" },
        ],
        connectId: [
          { required: true, message: "请输入接水点代号", trigger: "blur" },
        ],
        connectAddr: [
          { required: true, message: "请输入接水点地址", trigger: "blur" },
        ],
        branchCompany: [
          { required: true, message: "请输入所属分公司", trigger: "blur" },
        ],
        plot: [{ required: true, message: "请输入所属小区", trigger: "blur" }],
        usedType: [
          { required: true, message: "请输入用水类型", trigger: "change" },
        ],
        usedProp: [
          { required: true, message: "请输入用水类型", trigger: "change" },
        ],
        userId: [
          { required: true, message: "请输入用户编号", trigger: "blur" },
        ],
        username: [
          { required: true, message: "请输入用户名称", trigger: "blur" },
        ],
        phone: [
          {
            required: true,
            message: "请输入手机号",
            validator: checkMobile,
            trigger: "blur",
          },
        ],
        fixPhone: [
          { required: true, message: "请输入固定电话", trigger: "blur" },
        ],
        isTransfer: [
          { required: true, message: "请选择是否过户", trigger: "change" },
        ],
        isClose: [
          { required: true, message: "请选择是否销户", trigger: "change" },
        ],
        wMeterId: [
          { required: true, message: "请输入水表编号", trigger: "blur" },
        ],
        wMeterAddr: [
          { required: true, message: "请输入水表位置", trigger: "blur" },
        ],
        wMeterType: [
          { required: true, message: "请输入水表类型", trigger: "change" },
        ],
        wMeterSize: [
          { required: true, message: "请输入水表口径", trigger: "blur" },
        ],
        wMeterProp: [
          { required: true, message: "请输入水表性质", trigger: "blur" },
        ],
        wMeterManu: [
          { required: true, message: "请输入水表厂家", trigger: "blur" },
        ],
        meterReadAddr: [
          { required: true, message: "请输入抄表片区", trigger: "blur" },
        ],
        meterReadId: [
          { required: true, message: "请输入抄表区号", trigger: "blur" },
        ],
        isEpiboly: [
          { required: true, message: "请选择是否外包", trigger: "change" },
        ],
        balence: [
          {
            required: true,
            type: "number",
            message: "请输入余额",
            trigger: "blur",
          },
        ],
        countAddr: [
          { required: true, message: "请输入计量接水点", trigger: "blur" },
        ],
        payAddr: [
          { required: true, message: "请输入付费接水点", trigger: "blur" },
        ],
        payType: [
          { required: true, message: "请选择付费方式", trigger: "change" },
        ],
        accountType: [
          { required: true, message: "请选择开账方式", trigger: "blur" },
        ],
        status: [{ required: true, message: "请选择状态", trigger: "change" }],
        creatTime: [
          {
            required: true,
            type: "Date",
            message: "请输入创建时间",
            trigger: "blur",
          },
        ],
        updTime: [
          {
            required: true,
            type: "Date",
            message: "请输入更新时间",
            trigger: "blur",
          },
        ],
      },
      address: "",
    };
  },
  created() { },
  methods: {
    change() {
      this.$forceUpdate(); //强制刷新
    },
    getOweList() {
      //在前端分页代码
      console.log(this.oweInfos_demo);
      let begin = (this.queryInfo.pagenum - 1) * this.queryInfo.pagesize;
      let end = this.queryInfo.pagenum * this.queryInfo.pagesize;
      this.oweInfos = this.oweInfos_demo.slice(begin, end);
      this.queryInfo.pagecount = this.oweInfos_demo.length;
      //   console.log(this.oweInfos_demo.length, this.queryInfo.pagesize, this.queryInfo.pagecount,Math.ceil(this.queryInfo.pagecount));
    },
    queryOweList(obj) {
      this.getOweList();
    },
    handleEdit(index, row) {
      console.log(
        "操作第" + index + "个目录:",
        "\n数据为oweInfos" + this.oweInfos[index].userId
      );
      this.editConnectForm = this.oweInfos[index];
      this.showEditDialog();
      this.editDisable = false;
      this.dialogTitle = "修改接水点信息";
    },
    handleQuery(index, row) {
      console.log(
        "查看第" + index + "个目录:",
        "\n数据为oweInfos" + this.oweInfos[index].userId
      );
      this.editConnectForm = this.oweInfos[index];
      this.showEditDialog();
      this.editDisable = true;
      this.dialogTitle = "查询接水点信息";
    },
    handleDelete(index, row) {
      console.log("删除第" + index + "个目录");
    },

    handleSizeChange(newSize) {
      console.log(newSize);
      this.queryInfo.pagesize = newSize; //重新指定每页数据量
      this.getOweList();
    },
    //监听 页码值 改变的事件
    handleCurrentChange(newPage) {
      console.log(newPage);
      this.queryInfo.pagenum = newPage; //重新指定当前页
      this.getOweList();
    },
    editDialogClosed() {
      this.$refs.editConnectFormRef.resetFields();
    },
    showEditDialog() {
      this.editDialogVisible = true;
    },
    getLocation(obj) {
      this.showLocation = true;
      console.log("getlocation:", obj);
      this.locationInput = obj; //记录哪个框唤醒的，后续值输入到哪个框
    },
    editLocationDialogClosed() {
      this.showLocation = false;
      console.log(this.address);
      this[this.locationInput](); //动态选择需要把地图输入到哪个框内
    },
    //定义方法赋值
    queryInfo_connectAddr() {
      this.queryInfo.connectAddr = this.address;
    },
    editConnectForm_connectAddr() {
      this.editConnectForm.connectAddr = this.address;
    },
    editConnectForm_wMeterAddr() {
      this.editConnectForm.wMeterAddr = this.address;
    },
    editConnectForm_payAddr() {
      this.editConnectForm.payAddr = this.address;
    },
    editConnectForm_countAddr() {
      this.editConnectForm.countAddr = this.address;
    },

    test(data) {
      console.log("执行了test data：", data);
    },
    showMapInformation(data) {
      this.address = data.address;
    },
  },
};
</script>

<style scoped></style>
