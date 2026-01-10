<template slot-scope="scope">
  <div class="merchant_view_box">
    <el-breadcrumb separator-class="el-icon-arrow-right">
      <el-breadcrumb-item :to="{ path: '/monitor' }">首页</el-breadcrumb-item>
      <el-breadcrumb-item>客户管理</el-breadcrumb-item>
      <el-breadcrumb-item>抄表记录</el-breadcrumb-item>
    </el-breadcrumb>
    <!-- 卡片视图 -->
    <div class="merchant-card">
      <el-form :mode="this.queryInfo" label-width="80px">
        <el-row :gutter="25"><!-- gutter是指定每个分栏的间隔 -->
          <el-col :span="6">
            <el-form-item label="接水点编号" style="white-space: nowrap">
              <el-input placeholder="请输入内容" v-model="queryInfo.connectId" clearable @clear="getConnectsList()">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="6">
            <el-form-item label="用户编号">
              <el-input placeholder="请输入内容" v-model="queryInfo.userId">
              </el-input>
            </el-form-item>
          </el-col>

          <el-col :span="6">
            <el-form-item label="旧水表编号"><!--查询标签-->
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
        <el-row :gutter="25"><!-- gutter是指定每个分栏的间隔 -->
          <el-col :span="6">
            <el-form-item label="用户名称"><!--查询标签-->
              <!-- 分栏一共占24格，给搜索框7格，添加按钮4格 -->
              <!-- 搜索与添加区域 -->
              <el-input placeholder="请输入内容" v-model="queryInfo.userId">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="6">
            <el-form-item label="水表位置">
              <el-input placeholder="请输入内容" v-model="queryInfo.wMeterAddr">
                <el-button slot="append" icon="el-icon-location-outline"
                  @click="getLocation('queryInfo_wMeterAddr')"></el-button>
              </el-input>
            </el-form-item>
          </el-col>

          <el-col :span="1">
            <el-form-item label="查询范围"><!--查询标签-->
              <el-date-picker v-model="queryInfo.queryDate" type="datetimerange" align="right" start-placeholder="开始日期"
                end-placeholder="结束日期" :default-time="['12:00:00', '08:00:00']">
              </el-date-picker>
            </el-form-item>
          </el-col>
        </el-row>
      </el-form>
      <el-table :data="meterReadInfos" style="width: auto" border stripe>
        <el-table-column prop="connectId" label="接水点编号" width="80px">
        </el-table-column>
        <el-table-column prop="connectAddr" label="接水点地址" width="150px"></el-table-column>
        <el-table-column prop="userId" label="用户编号" width="50px">
        </el-table-column>
        <el-table-column prop="username" label="用户姓名" width="50px"></el-table-column>
        <el-table-column prop="wMeterCount" label="水表抄数" width="50px">
        </el-table-column>
        <el-table-column prop="wMeterOper" label="抄表人" width="50px">
        </el-table-column>
        <el-table-column prop="oper" label="操作" width="50px">
          <template slot-scope="scope">
            <el-button type="primary" icon="el-icon-search" size="mini"
              @click="handleQuery(scope.$index, scope.row)"></el-button>
            <el-button type="warning" icon="el-icon-setting" size="mini"
              @click="handleEdit(scope.$index, scope.row)"></el-button>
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
    <el-dialog :title="dialogTitle" :visible.sync="editDialogVisible" width="60%" :close-on-click-model="false"
      style="text-align: center; align-items: center">
      <el-form :rules="editMeterReadFormRules" ref="editMeterReadForm" :model="editMeterReadForm">
        <el-descriptions class="margin-top" :column="2" :size="size" border>
          <el-descriptions-item span="2">
            <template slot="label">
              <i class="el-icon-user"></i>
              接水点编号
            </template>
            {{ editMeterReadForm.connectId }}
          </el-descriptions-item>
          <el-descriptions-item span="2">
            <template slot="label">
              <i class="el-icon-mobile-phone"></i>
              接水点地址 </template><el-form-item prop="branchCompany">
              <el-input v-model="editMeterReadForm.connectAddr" :disabled="editDisable" name="connectAddr">
                <el-button v-if="!editDisable" slot="append" icon="el-icon-location-outline"
                  @click="getLocation('editMeterReadForm_connectAddr')"></el-button></el-input></el-form-item>
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-mobile-phone"></i>
              用户编号
            </template>
            <el-form-item prop="userId">
              <el-input v-model="editMeterReadForm.userId" :disabled="true"></el-input></el-form-item>
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-location-outline"></i>
              用户名称
            </template>
            <el-form-item prop="username">
              <el-input v-model="editMeterReadForm.username" :disabled="editDisable"></el-input>
            </el-form-item>
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-location-outline"></i>
              新水表编号
            </template>
            <el-form-item prop="newMeterNo">
              <el-input v-model="editMeterReadForm.newMeterNo" :disabled="editDisable"></el-input>
            </el-form-item>
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-location-outline"></i>
              旧水表编号
            </template>
            <el-form-item prop="oldMeterNo">
              <el-input v-model="editMeterReadForm.oldMeterNo" :disabled="editDisable"></el-input>
            </el-form-item>
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-location-outline"></i>
              抄表日期
            </template>
            <el-form-item prop="readDate">
              <el-input v-model="editMeterReadForm.readDate" :disabled="editDisable"></el-input>
            </el-form-item>
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-location-outline"></i>
              新水表口径
            </template>
            <el-form-item prop="newMeterSize">
              <el-input v-model="editMeterReadForm.newMeterSize" :disabled="editDisable"></el-input>
            </el-form-item>
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-location-outline"></i>
              水表抄数
            </template>
            <el-form-item prop="wMeterCount">
              <el-input v-model="editMeterReadForm.wMeterCount" :disabled="editDisable"></el-input>
            </el-form-item>
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-location-outline"></i>
              抄表人
            </template>
            <el-form-item prop="wMeterOper">
              <el-input v-model="editMeterReadForm.wMeterOper" :disabled="editDisable"></el-input>
            </el-form-item>
          </el-descriptions-item>
          <el-descriptions-item span="2">
            <template slot="label">
              <i class="el-icon-location-outline"></i>
              换表原因
            </template>
            <el-form-item prop="cReason">
              <el-input type="textarea" :autosize="{ minRows: 3, maxRows: 5 }" v-model="editMeterReadForm.cReason"
                :disabled="editDisable"></el-input>
            </el-form-item>
          </el-descriptions-item>
        </el-descriptions>
        <span slot="footer" class="dialog-footer">
          <el-button @click="editDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="editDialogVisible = false">确定</el-button>
        </span>
      </el-form>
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
import mymap from "./myMap.vue";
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

      queryInfo: {
        connectId: "",
        wMeterAddr: "",
        userId: "",
        username: "",
        queryDate: "",
        endDate: "",
        pagenum: 1, //当前的页数
        pagesize: 10, //每页的数量
        pagecount: 1, //
      },
      editDisable: false,
      dialogTitle: "提示框",
      meterReadInfos: [], //分页后数据
      meterReadInfos_demo: [
        //假数据
        {
          connectId: "110011",
          connectAddr: "上海市普陀区金沙江路 1518 弄",
          userId: "x123123",
          username: 'zuosc',
          newMeterNo: '124122',
          oldMeterNo: '4212321',
          readDate: '2023-01-21',
          newMeterSize: '20',
          cReason: '水表老旧',
          wMeterCount: '254',
          wMeterOper: '徐欢',

        },
        {
          connectId: "110011",
          connectAddr: "上海市普陀区金沙江路 1518 弄",
          branchCompany: "岳麓区A分公司",
          plot: "天马小区",
          usedType: "01",
          usedProp: "01",
          userId: "C0123ZX0",
          username: "徐彪",
          phone: "18142126395",
          fixPhone: "021-421523",
          isTransfer: true,
          isClose: false,
          wMeterId: "123819023",
          wMeterAddr: "上海市普陀区金沙江路 1518 弄",
          wMeterType: "01",
          wMeterSize: "15mm",
          wMeterProp: "01",
          wMeterManu: "长沙XXX制造公司",
          meterReadId: "123421",
          meterReadAddr: "上海市普陀区金沙江路 1518 弄",
          isEpiboly: true,
          balence: 52.21,
          countAddr: "上海市普陀区金沙江路 1518 弄",
          payAddr: "上海市普陀区金沙江路 1518 弄",
          payType: "01",
          accountType: "01",
          status: "01",
          creatTime: "2023-09-11 12:23:00",
          updTime: "2023-09-11 12:23:00",
        },
        {
          connectId: "110011",
          connectAddr: "上海市普陀区金沙江路 1518 弄",
          branchCompany: "岳麓区A分公司",
          plot: "天马小区",
          usedType: "01",
          usedProp: "01",
          userId: "C0123ZX0",
          username: "徐彪",
          phone: "18142126395",
          fixPhone: "021-421523",
          isTransfer: true,
          isClose: false,
          wMeterId: "123819023",
          wMeterAddr: "上海市普陀区金沙江路 1518 弄",
          wMeterType: "01",
          wMeterSize: "15mm",
          wMeterProp: "01",
          wMeterManu: "长沙XXX制造公司",
          meterReadId: "123421",
          meterReadAddr: "上海市普陀区金沙江路 1518 弄",
          isEpiboly: true,
          balence: 52.21,
          countAddr: "上海市普陀区金沙江路 1518 弄",
          payAddr: "上海市普陀区金沙江路 1518 弄",
          payType: "01",
          accountType: "01",
          status: "01",
          creatTime: "2023-09-11 12:23:00",
          updTime: "2023-09-11 12:23:00",
        },
        {
          connectId: "110011",
          connectAddr: "上海市普陀区金沙江路 1518 弄",
          branchCompany: "岳麓区A分公司",
          plot: "天马小区",
          usedType: "01",
          usedProp: "01",
          userId: "C0123ZX0",
          username: "徐彪",
          phone: "18142126395",
          fixPhone: "021-421523",
          isTransfer: true,
          isClose: false,
          wMeterId: "123819023",
          wMeterAddr: "上海市普陀区金沙江路 1518 弄",
          wMeterType: "01",
          wMeterSize: "15mm",
          wMeterProp: "01",
          wMeterManu: "长沙XXX制造公司",
          meterReadId: "123421",
          meterReadAddr: "上海市普陀区金沙江路 1518 弄",
          isEpiboly: true,
          balence: 52.21,
          countAddr: "上海市普陀区金沙江路 1518 弄",
          payAddr: "上海市普陀区金沙江路 1518 弄",
          payType: "01",
          accountType: "01",
          status: "01",
          creatTime: "2023-09-11 12:23:00",
          updTime: "2023-09-11 12:23:00",
        },
        {
          connectId: "110011",
          connectAddr: "上海市普陀区金沙江路 1518 弄",
          branchCompany: "岳麓区A分公司",
          plot: "天马小区",
          usedType: "01",
          usedProp: "01",
          userId: "C0123ZX0",
          username: "徐彪",
          phone: "18142126395",
          fixPhone: "021-421523",
          isTransfer: true,
          isClose: false,
          wMeterId: "123819023",
          wMeterAddr: "上海市普陀区金沙江路 1518 弄",
          wMeterType: "01",
          wMeterSize: "15mm",
          wMeterProp: "01",
          wMeterManu: "长沙XXX制造公司",
          meterReadId: "123421",
          meterReadAddr: "上海市普陀区金沙江路 1518 弄",
          isEpiboly: true,
          balence: 52.21,
          countAddr: "上海市普陀区金沙江路 1518 弄",
          payAddr: "上海市普陀区金沙江路 1518 弄",
          payType: "01",
          accountType: "01",
          status: "01",
          creatTime: "2023-09-11 12:23:00",
          updTime: "2023-09-11 12:23:00",
        },
      ],
      editDialogVisible: false,
      editMeterReadForm: {},
      editMeterReadFormRules: {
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
      console.log(this.meterReadInfos_demo);
      let begin = (this.queryInfo.pagenum - 1) * this.queryInfo.pagesize;
      let end = this.queryInfo.pagenum * this.queryInfo.pagesize;
      this.meterReadInfos = this.meterReadInfos_demo.slice(begin, end);
      this.queryInfo.pagecount = this.meterReadInfos_demo.length;
      //   console.log(this.meterReadInfos_demo.length, this.queryInfo.pagesize, this.queryInfo.pagecount,Math.ceil(this.queryInfo.pagecount));
    },
    queryConnectsList(obj) {
      this.getConnectsList();
    },
    handleEdit(index, row) {
      console.log(
        "操作第" + index + "个目录:",
        "\n数据为meterReadInfos" + this.meterReadInfos[index].userId
      );
      this.editMeterReadForm = this.meterReadInfos[index];
      this.showEditDialog();
      this.editDisable = false;
      this.dialogTitle = "修改接水点信息";
    },
    handleQuery(index, row) {
      console.log(
        "查看第" + index + "个目录:",
        "\n数据为meterReadInfos" + this.meterReadInfos[index].userId
      );
      this.editMeterReadForm = this.meterReadInfos[index];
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
      this.$refs.editMeterReadFormRef.resetFields();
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
    editMeterReadForm_connectAddr() {
      this.editMeterReadForm.connectAddr = this.address;
    },
    editMeterReadForm_wMeterAddr() {
      this.editMeterReadForm.wMeterAddr = this.address;
    },
    editMeterReadForm_payAddr() {
      this.editMeterReadForm.payAddr = this.address;
    },
    editMeterReadForm_countAddr() {
      this.editMeterReadForm.countAddr = this.address;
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
