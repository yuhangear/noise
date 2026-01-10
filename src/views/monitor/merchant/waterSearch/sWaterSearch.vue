<template slot-scope="scope">
  <div class="merchant_view_box">
    <!-- 页首导航 -->
    <el-breadcrumb separator-class="el-icon-arrow-right">
      <el-breadcrumb-item :to="{ path: '/monitor' }">首页</el-breadcrumb-item>
      <el-breadcrumb-item>客户管理</el-breadcrumb-item>
      <el-breadcrumb-item>应收水费查询</el-breadcrumb-item>
    </el-breadcrumb>
    <!-- 卡片视图 -->
    <div class="merchant-card">
      <el-form :mode="this.queryInfo" label-width="80px">
        <el-row :gutter="25"><!-- gutter是指定每个分栏的间隔 -->
          <el-col :span="7">
            <el-form-item label="分公司" style="white-space: nowrap">
              <el-input placeholder="请输入内容" v-model="queryInfo.branchCompany">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="用户编号" style="white-space: nowrap">
              <el-input placeholder="请输入内容" v-model="queryInfo.userId">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="用户名称" style="white-space: nowrap">
              <el-input placeholder="请输入内容" v-model="queryInfo.username">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="接水点编号" style="white-space: nowrap">
              <el-input placeholder="请输入内容" v-model="queryInfo.connectId">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="抄表片区" style="white-space: nowrap">
              <el-input placeholder="请输入内容" v-model="queryInfo.readArea">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="所属小区" style="white-space: nowrap">
              <el-input placeholder="请输入内容" v-model="queryInfo.plot">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="用水类型" style="white-space: nowrap">
              <el-input placeholder="请输入内容" v-model="queryInfo.usedType">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="水表编号" style="white-space: nowrap">
              <el-input placeholder="请输入内容" v-model="queryInfo.wMeterId">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="水表位置">
              <el-input placeholder="请输入内容" v-model="queryInfo.wMeterAddr">
                <el-button slot="append" icon="el-icon-location-outline"
                  @click="getLocation('queryInfo_wMeterAddr')"></el-button>
              </el-input>
            </el-form-item>
          </el-col>

          <el-col :span="7">
            <el-form-item label="梯度类型" style="white-space: nowrap">
              <el-select v-model="queryInfo.gradient">
                <el-option v-for="gradient in gradients" :key="gradient.value" :label="gradient.label"
                  :value="gradient.value" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="用户状态" style="white-space: nowrap">
              <el-select v-model="queryInfo.status" style="width: 100%">
                <el-option v-for="status in statuss" :key="status.value" :label="status.label" :value="status.value" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="查询范围"><!--查询标签-->
              <el-date-picker v-model="queryInfo.queryDate" type="datetimerange" align="right" start-placeholder="开始日期"
                end-placeholder="结束日期" :default-time="['12:00:00', '08:00:00']">
              </el-date-picker>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="催收员" style="white-space: nowrap">
              <el-input placeholder="请输入内容" v-model="queryInfo.collectors">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="外包抄表员" style="white-space: nowrap">
              <el-input placeholder="请输入内容" v-model="queryInfo.outsourceReader">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="外包抄表区号" style="white-space: nowrap">
              <el-input placeholder="请输入内容" v-model="queryInfo.outsourceReadArea">
              </el-input>
            </el-form-item>
          </el-col>
          <!-- gutter是指定每个分栏的间隔 -->
          <el-col :span="7">
            <el-form-item label="最小金额" style="white-space: nowrap">
              <el-input placeholder="请输入金额" v-model="queryInfo.minAmt">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="最大金额" style="white-space: nowrap">
              <el-input placeholder="请输入金额" v-model="queryInfo.maxAmt"></el-input>
            </el-form-item>
          </el-col>
          <el-col :span="3">
            <el-button type="primary" @click="queryConnectsList(this)">查询</el-button>
          </el-col>
        </el-row>
      </el-form>
      <el-table :data="sWaterInfos" style="width: auto" border stripe>
        <el-table-column prop="branchCompany" label="分公司"> </el-table-column>
        <el-table-column prop="userId" label="用户编号"></el-table-column>
        <el-table-column prop="username" label="用户名称"></el-table-column>
        <el-table-column prop="connectId" label="接水点编号"></el-table-column>
        <el-table-column prop="readArea" label="抄表片区"> </el-table-column>
        <el-table-column prop="plot" label="所属小区"></el-table-column>
        <el-table-column prop="usedType" label="用水类型">
          <template slot-scope="scope"><!--把table里面的内容赋值为scope-->
            <span v-for="option in usedTypes">
              <span v-if="scope.row.usedType == option.value">{{
                option.label
              }}</span>
            </span>
          </template>
        </el-table-column>
        <el-table-column prop="wMeterAddr" label="水表位置"></el-table-column>
        <el-table-column prop="wMeterId" label="水表编号"> </el-table-column>
        <el-table-column prop="paymentType" label="缴费类型">
          <template slot-scope="scope"><!--把table里面的内容赋值为scope-->
            <span v-for="option in paymentTypes">
              <span v-if="scope.row.paymentType == option.value">{{
                option.label
              }}</span>
            </span>
          </template> </el-table-column><!--option选择-->
        <el-table-column prop="AccountType" label="账务类型"></el-table-column><!--option选择-->
        <el-table-column prop="dueAmt" label="应缴金额"></el-table-column>
        <el-table-column prop="openAcountType" label="开账方式">
          <template slot-scope="scope"><!--把table里面的内容赋值为scope-->
            <span v-for="option in openAcountTypes">
              <span v-if="scope.row.paymentType == option.value">{{
                option.label
              }}</span>
            </span>
          </template> </el-table-column><!--option选择-->
        <el-table-column prop="OutDate" label="逾期天数"></el-table-column>
        <el-table-column prop="outDateAmt" label="滞纳金金额"></el-table-column>
        <el-table-column prop="outDateRate" label="滞纳金利率"></el-table-column>

        <el-table-column prop="collectors" label="催收员"> </el-table-column>
        <el-table-column prop="outsourceReader" label="外包抄表员"></el-table-column>
        <el-table-column prop="outsourceReadArea" label="外包抄表区号"></el-table-column>
        <el-table-column prop="gradient" label="梯度类型">
          <template slot-scope="scope"><!--把table里面的内容赋值为scope-->
            <span v-for="option in gradients">
              <span v-if="scope.row.gradient == option.value">{{
                option.label
              }}</span>
            </span>
          </template></el-table-column><!--option选择-->
        <el-table-column prop="lastReadNum" label="上次抄数"> </el-table-column>
        <el-table-column prop="ReadNum" label="本次抄数"></el-table-column>
        <el-table-column prop="status" label="用户状态" width="50px">
          <template slot-scope="scope"><!--把table里面的内容赋值为scope-->
            <span v-for="option in statuss">
              <span v-if="scope.row.status == option.value">{{
                option.label
              }}</span>
            </span>
          </template> </el-table-column><!--option选择-->
        <el-table-column prop="setlTime" label="结算时间"></el-table-column>
        <el-table-column prop="billStatus" label="账单状态">
          <template slot-scope="scope"><!--把table里面的内容赋值为scope-->
            <span v-for="option in billStatuss">
              <span v-if="scope.row.status == option.value">{{
                option.label
              }}</span>
            </span>
          </template> </el-table-column><!--option选择-->
        <el-table-column prop="sendType" label="寄出方式">
          <template slot-scope="scope"><!--把table里面的内容赋值为scope-->
            <span v-for="option in sendTypes">
              <span v-if="scope.row.status == option.value">{{
                option.label
              }}</span>
            </span>
          </template>
        </el-table-column>
        <el-table-column prop="sendCount" label="寄出次数"></el-table-column>
        <el-table-column prop="oper" label="操作" width="150px">
          <template slot-scope="scope">
            <el-button type="primary" icon="el-icon-download" size="mini"
              @click="handleQuery(scope.$index, scope.row)">账单下载</el-button>
          </template>
        </el-table-column>
      </el-table>
      <!-- 分页区域 -->
      <el-pagination @size-change="handleSizeChange" @current-change="handleCurrentChange"
        :current-page="queryInfo.pagenum" :page-sizes="[1, 2, 5, 10]" :page-size="queryInfo.pagesize"
        layout="total, sizes, prev, pager, next, jumper" :total="queryInfo.pagecount">
      </el-pagination>
    </div>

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
import axios from 'axios';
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
      gradients: [
        {
          label: "第一梯度",
          value: "00",
        },
        {
          label: "第二梯度",
          value: "01",
        },
        {
          label: "第三梯度",
          value: "02",
        },
      ],
      //缴费类型
      paymentTypes: [
        {
          label: "自助缴费",
          value: "00",
        },
        {
          label: "网点缴费",
          value: "01",
        },
        {
          label: "第三方平台缴费",
          value: "02",
        },
        {
          label: "银行缴费",
          value: "03",
        },
      ],
      //开账方式
      openAcountTypes: [
        {
          label: "软件开账",
          value: "01",
        },
        {
          label: "自制开账",
          value: "02",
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
          label: "特殊用水",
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
      billStatuss: [
        {
          label: '未寄出',
          value: '00',

        },
        {
          label: '已寄出',
          value: '01',

        },
        {
          label: '已到达',
          value: '02',

        },
      ],
      sendTypes: [
        {
          label: '邮寄',
          value: '00',

        },
        {
          label: '自取',
          value: '01',

        },
      ],
      queryInfo: {
        branchCompany: "A公司",
        userId: "10001",
        username: "zuosc",
        connectId: "204123",
        readArea: "上海市普陀区金沙江路 1518 弄",
        plot: "A小区",
        usedType: "01",
        OutDate: 15,
        outDateAmt: "20.00",
        outDateRate: "0.001",
        wMeterAddr: "上海市普陀区金沙江路 1518 弄 ",
        wMeterId: "sfaweaaa",
        paymentType: "01",
        AccountType: "01",
        dueAmt: "20.52",
        openAcountType: "01",
        collectors: "抄表人A",
        outsourceReader: "外包人A",
        outsourceReadArea: "10002A",
        gradient: "01",
        lastReadNum: "50",
        ReadNum: "150",
        status: "01",
        setlTime: "2023-01-05",
        billStatus: '01',
        sendType: '01',
        sendCount: 3,
        pagenum: 1, //当前的页数
        pagesize: 10, //每页的数量
        pagecount: 1, //
      },
      editDisable: false,
      dialogTitle: "提示框",
      sWaterInfos: [], //分页后数据
      sWaterInfos_demo: [
        //假数据
        {
          branchCompany: "A公司",
          userId: "10001",
          username: "zuosc",
          connectId: "204123",
          readArea: "上海市普陀区金沙江路 1518 弄",
          plot: "A小区",
          usedType: "01",
          OutDate: 15,
          outDateAmt: "20.00",
          outDateRate: "0.001",
          wMeterAddr: "上海市普陀区金沙江路 1518 弄 ",
          wMeterId: "sfaweaaa",
          paymentType: "01",
          AccountType: "01",
          dueAmt: "20.52",
          openAcountType: "01",
          collectors: "抄表人A",
          outsourceReader: "外包人A",
          outsourceReadArea: "10002A",
          gradient: "01",
          lastReadNum: "50",
          ReadNum: "150",
          status: "01",
          setlTime: "2023-01-05",
          billStatus: '01',
          sendType: '01',
          sendCount: 3,
        },
        {
          branchCompany: "A公司",
          userId: "10001",
          username: "zuosc",
          connectId: "204123",
          readArea: "上海市普陀区金沙江路 1518 弄",
          plot: "A小区",
          usedType: "01",

          wMeterAddr: "上海市普陀区金沙江路 1518 弄 ",
          wMeterId: "sfaweaaa",
          paymentType: "01",
          AccountType: "01",
          dueAmt: "20.52",
          openAcountType: "01",
          collectors: "抄表人A",
          outsourceReader: "外包人A",
          outsourceReadArea: "10002A",
          gradient: "01",
          lastReadNum: "50",
          ReadNum: "150",
          status: "01",
          setlTime: "2023-01-05",
        },
        {
          branchCompany: "A公司",
          userId: "10001",
          username: "zuosc",
          connectId: "204123",
          readArea: "上海市普陀区金沙江路 1518 弄",
          plot: "A小区",
          usedType: "01",

          wMeterAddr: "上海市普陀区金沙江路 1518 弄 ",
          wMeterId: "sfaweaaa",
          paymentType: "01",
          AccountType: "01",
          dueAmt: "20.52",
          openAcountType: "01",
          collectors: "抄表人A",
          outsourceReader: "外包人A",
          outsourceReadArea: "10002A",
          gradient: "01",
          lastReadNum: "50",
          ReadNum: "150",
          status: "01",
          setlTime: "2023-01-05",
        },
        {
          branchCompany: "A公司",
          userId: "10001",
          username: "zuosc",
          connectId: "204123",
          readArea: "上海市普陀区金沙江路 1518 弄",
          plot: "A小区",
          usedType: "01",

          wMeterAddr: "上海市普陀区金沙江路 1518 弄 ",
          wMeterId: "sfaweaaa",
          paymentType: "01",
          AccountType: "01",
          dueAmt: "20.52",
          openAcountType: "01",
          collectors: "抄表人A",
          outsourceReader: "外包人A",
          outsourceReadArea: "10002A",
          gradient: "01",
          lastReadNum: "50",
          ReadNum: "150",
          status: "01",
          setlTime: "2023-01-05",
        },
        {
          branchCompany: "A公司",
          userId: "10001",
          username: "zuosc",
          connectId: "204123",
          readArea: "上海市普陀区金沙江路 1518 弄",
          plot: "A小区",
          usedType: "01",

          wMeterAddr: "上海市普陀区金沙江路 1518 弄 ",
          wMeterId: "sfaweaaa",
          paymentType: "01",
          AccountType: "01",
          dueAmt: "20.52",
          openAcountType: "01",
          collectors: "抄表人A",
          outsourceReader: "外包人A",
          outsourceReadArea: "10002A",
          gradient: "01",
          lastReadNum: "50",
          ReadNum: "150",
          status: "01",
          setlTime: "2023-01-05",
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
    getConnectsList() {
      if (this.$isaxios) {
        axios.post('/api/waterSearch/getInvoiceForm', this.queryInfo).then(
          res => {
            if (res.status == '200') {
              console.log("请求成功", res)
              this.sWaterInfos = res.data.list;
              this.queryInfo.pagecount = res.data.pagecount;
            } else {
              console.log("正在请求", res)
            }
            //提供数据：search组件要给list组件传递数据，就要触发list组件中的自定义事件并携带要传递的数据
            //请求成功后更新list里面的数据
          },
          error => {
            console.log("请求失败", error.message)
            //请求失败后更新list里面的数据
          }
        )

      } else {

        // axios.get('http://10.69.4.218:8080/getJson?name=test1').then(
        //   res=>{
        //     console.log("请求成功",res)
        //     //提供数据：search组件要给list组件传递数据，就要触发list组件中的自定义事件并携带要传递的数据
        //     //请求成功后更新list里面的数据
        //   },
        //   error =>{
        //     console.log("请求成功",error.message)
        //     //请求失败后更新list里面的数据
        //   }
        // )

        console.log(this.sWaterInfos_demo);
        let begin = (this.queryInfo.pagenum - 1) * this.queryInfo.pagesize;
        let end = this.queryInfo.pagenum * this.queryInfo.pagesize;
        this.sWaterInfos = this.sWaterInfos_demo.slice(begin, end);
        this.queryInfo.pagecount = this.sWaterInfos_demo.length;
      }



      //在前端分页代码

      //   console.log(this.sWaterInfos_demo.length, this.queryInfo.pagesize, this.queryInfo.pagecount,Math.ceil(this.queryInfo.pagecount));
    },
    queryConnectsList(obj) {
      this.getConnectsList();
    },
    handleEdit(index, row) {
      console.log(
        "操作第" + index + "个目录:",
        "\n数据为sWaterInfos" + this.sWaterInfos[index].userId
      );
      this.editConnectForm = this.sWaterInfos[index];
      this.showEditDialog();
      this.editDisable = false;
      this.dialogTitle = "修改接水点信息";
    },
    handleQuery(index, row) {
      console.log(
        "查看第" + index + "个目录:",
        "\n数据为sWaterInfos" + this.sWaterInfos[index].userId
      );
      this.editConnectForm = this.sWaterInfos[index];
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
    queryInfo_wMeterAddr() {
      this.queryInfo.wMeterAddr = this.address;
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
