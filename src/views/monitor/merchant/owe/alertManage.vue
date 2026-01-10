<template slot-scope="scope">
  <div class="merchant_view_box">
    <!-- 页首导航 -->
    <el-breadcrumb separator-class="el-icon-arrow-right">
      <el-breadcrumb-item :to="{ path: '/monitor' }">首页</el-breadcrumb-item>
      <el-breadcrumb-item>客户管理</el-breadcrumb-item>
      <el-breadcrumb-item>报警管理</el-breadcrumb-item>
    </el-breadcrumb>
    <!-- 卡片视图 -->
    <div class="merchant-card">
      <el-form :mode="this.queryInfo" label-width="80px">
        <el-row :gutter="25"><!-- gutter是指定每个分栏的间隔 -->
          <el-col :span="7">
            <el-form-item label="预警编号" style="white-space: nowrap">
              <el-input placeholder="请输入内容" v-model="queryInfo.query" clearable @clear="getConnectsList()">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="用户编号">
              <el-input placeholder="请输入内容" v-model="queryInfo.connectAddr">
              </el-input>
            </el-form-item>
          </el-col>

          <el-col :span="7">
            <el-form-item label="联系电话"><!--查询标签-->
              <!-- 分栏一共占24格，给搜索框7格，添加按钮4格 -->
              <!-- 搜索与添加区域 -->
              <el-input placeholder="请输入内容" v-model="queryInfo.idNo">
              </el-input>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20"><!-- gutter是指定每个分栏的间隔 -->
          <el-col :span="7">
            <el-form-item label="预警时间"><!--查询标签-->
              <!-- 分栏一共占24格，给搜索框7格，添加按钮4格 -->
              <!-- 搜索与添加区域 -->
              <el-input placeholder="请输入内容" v-model="queryInfo.userId">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="预警状态"><!--查询标签-->
              <!-- 分栏一共占24格，给搜索框7格，添加按钮4格 -->
              <!-- 搜索与添加区域 -->
              <el-input placeholder="请输入内容" v-model="queryInfo.idNo">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="6">
            <el-button type="primary" @click="queryConnectsList(this)">查询</el-button>
          </el-col>
        </el-row>
      </el-form>
      <el-table :data="alertInfos" style="width: 70%" border stripe>
        <el-table-column prop="alertNo" label="预警编号" width="80px">
        </el-table-column>
        <el-table-column prop="userNo" label="用户编号" width="80px"></el-table-column>
        <el-table-column prop="alertTime" label="预警时间" width="50px">
        </el-table-column>
        <el-table-column prop="alertStatus" label="预警状态" width="50px">
          <template slot-scope="scope"><!--把table里面的内容赋值为scope-->
            <span v-for="option in alertStatuss">
              <span v-if="scope.row.alertStatus == option.value">{{
                option.label
              }}</span>
            </span>
          </template>
        </el-table-column>
        <el-table-column prop="phone" label="联系电话" width="180px">
        </el-table-column>
        <el-table-column prop="remark" label="备注信息" width="180px">
        </el-table-column>
        <el-table-column prop="oper" label="操作" width="150px">
          <template slot-scope="scope">
            <el-button type="primary" icon="el-icon-edit" size="mini"
              @click="handleEdit(scope.$index, scope.row)">修改状态</el-button>
          </template>
        </el-table-column>
      </el-table>
      <!-- 分页区域 -->
      <el-pagination @size-change="handleSizeChange" @current-change="handleCurrentChange"
        :current-page="queryInfo.pagenum" :page-sizes="[1, 2, 5, 10]" :page-size="queryInfo.pagesize"
        layout="total, sizes, prev, pager, next, jumper" :total="queryInfo.pagecount">
      </el-pagination>
    </div>
    <!--个人信息修改弹出框-->
    <!--css下载地址 https://cdn.bytedance.com/?query=element-ui&version=2.15.7-->
    <el-dialog :title="dialogTitle" :visible.sync="editDialogVisible" width="30%" :close-on-click-model="false"
      style="text-align: center; align-items: center">
      <el-form :rules="alertFormRules" ref="alertForm" :model="alertForm">
        <el-descriptions class="margin-top" :column="2" :size="size" border>
          <el-descriptions-item span="2">
            <template slot="label">
              <i class="el-icon-user"></i>
              预警编号
            </template>
            {{ alertForm.alertNo }}
          </el-descriptions-item>
          <el-descriptions-item span="2">
            <template slot="label">
              <i class="el-icon-user"></i>
              用户编号
            </template>
            {{ alertForm.userNo }}
          </el-descriptions-item>
          <el-descriptions-item span="2">
            <template slot="label">
              <i class="el-icon-user"></i>
              预警时间
            </template>
            {{ alertForm.alertTime }}
          </el-descriptions-item>
          <el-descriptions-item span="2">
            <template slot="label">
              <i class="el-icon-user"></i>
              预警状态
            </template>
            <span v-for="option in alertStatuss">
              <span v-if="alertFormalertStatus == option.value">{{
                option.label
              }}</span>
            </span>
            <el-select v-model="alertForm.alertStatus" style="width: 100%">
              <el-option v-for="option in alertStatuss" :key="option.value" :label="option.label" :value="option.value" />
            </el-select>
          </el-descriptions-item>
          <el-descriptions-item span="2">
            <template slot="label">
              <i class="el-icon-user"></i>
              联系电话
            </template>
            {{ alertForm.phone }}
          </el-descriptions-item>
          <el-descriptions-item span="2">
            <template slot="label">
              <i class="el-icon-user"></i>
              备注信息
            </template>
            {{ alertForm.remark }}
          </el-descriptions-item>
        </el-descriptions>
      </el-form>
      <div slot="footer" class="dialog-footer">
        <el-button type="primary">保存</el-button>
        <!-- <el-button type="primary" v-on:click="editLocationDialogClosed2()">确定</el-button> -->
        <el-button @click="showLocation = false">取消</el-button>
      </div>
    </el-dialog>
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

      alertStatuss: [
        {
          label: '无预警',
          value: '01',
        },
        {
          label: '短信预警',
          value: '02',
        },
        {
          label: '通知单预警',
          value: '03',
        },
        {
          label: '短信与通知单',
          value: '04',
        },
        {
          label: '人工预警',
          value: '05',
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
      alertInfos: [], //分页后数据
      alertInfos_demo: [
        //假数据
        {
          alertNo: '1100001',
          userNo: '110001',
          alertTime: '2023-02-04',
          alertStatus: '03',
          phone: '18186104387',
          remark: '已告警',

        },
        //假数据
        {
          alertNo: '1100001',
          userNo: '110001',
          alertTime: '2023-02-04',
          alertStatus: '03',
          phone: '18186104387',
          remark: '已告警',

        },
        //假数据
        {
          alertNo: '1100001',
          userNo: '110001',
          alertTime: '2023-02-04',
          alertStatus: '03',
          phone: '18186104387',
          remark: '已告警',

        },
        //假数据
        {
          alertNo: '1100001',
          userNo: '110001',
          alertTime: '2023-02-04',
          alertStatus: '03',
          phone: '18186104387',
          remark: '已告警',

        },
      ],
      editDialogVisible: false,
      alertForm: {},
      alertFormRules: {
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
    getConnectsList() {
      //在前端分页代码
      console.log(this.alertInfos_demo);
      let begin = (this.queryInfo.pagenum - 1) * this.queryInfo.pagesize;
      let end = this.queryInfo.pagenum * this.queryInfo.pagesize;
      this.alertInfos = this.alertInfos_demo.slice(begin, end);
      this.queryInfo.pagecount = this.alertInfos_demo.length;
      //   console.log(this.alertInfos_demo.length, this.queryInfo.pagesize, this.queryInfo.pagecount,Math.ceil(this.queryInfo.pagecount));
    },
    queryConnectsList(obj) {
      this.getConnectsList();
    },
    handleEdit(index, row) {
      console.log(
        "操作第" + index + "个目录:",
        "\n数据为alertInfos" + this.alertInfos[index].userId
      );
      this.alertForm = this.alertInfos[index];
      this.showEditDialog();
      this.editDisable = false;
      this.dialogTitle = "修改预警信息";
    },
    handleQuery(index, row) {
      console.log(
        "查看第" + index + "个目录:",
        "\n数据为alertInfos" + this.alertInfos[index].userId
      );
      this.alertForm = this.alertInfos[index];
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
      this.getConnectsList();
    },
    //监听 页码值 改变的事件
    handleCurrentChange(newPage) {
      console.log(newPage);
      this.queryInfo.pagenum = newPage; //重新指定当前页
      this.getConnectsList();
    },
    editDialogClosed() {
      this.$refs.alertFormRef.resetFields();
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
    alertForm_connectAddr() {
      this.alertForm.connectAddr = this.address;
    },
    alertForm_wMeterAddr() {
      this.alertForm.wMeterAddr = this.address;
    },
    alertForm_payAddr() {
      this.alertForm.payAddr = this.address;
    },
    alertForm_countAddr() {
      this.alertForm.countAddr = this.address;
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
