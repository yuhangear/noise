<template slot-scope="scope">
  <div class="merchant_view_box">
    <!-- 页首导航 -->
    <el-breadcrumb separator-class="el-icon-arrow-right">
      <el-breadcrumb-item :to="{ path: '/monitor' }">首页</el-breadcrumb-item>
      <el-breadcrumb-item>收费管理</el-breadcrumb-item>
      <el-breadcrumb-item>缴费管理</el-breadcrumb-item>
      <el-breadcrumb-item>银行代扣</el-breadcrumb-item>
      <el-breadcrumb-item>缴费记录查询</el-breadcrumb-item>
    </el-breadcrumb>
    <!-- 卡片视图 -->
    <div class="merchant-card">
      <el-form :mode="this.queryInfo" label-width="80px">
        <el-row :gutter="25"
          ><!-- gutter是指定每个分栏的间隔 -->
          <el-col :span="7">
            <el-form-item label="批次号" style="white-space: nowrap">
              <el-input placeholder="请输入内容" v-model="queryInfo.batchNo">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="签约银行代码">
              <el-input placeholder="缴费编号" v-model="queryInfo.bankNo">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="对账日期">
              <el-input placeholder="签约银行代码" v-model="queryInfo.recDate">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="对账时间">
              <el-input placeholder="签约账号" v-model="queryInfo.recTime">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="对账文件名">
              <el-input
                placeholder="签约账户名称"
                v-model="queryInfo.recFileName"
              >
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="6">
            <el-button type="primary" @click="queryWhRecsList(this)"
              >查询</el-button
            >
          </el-col>
        </el-row>
      </el-form>
      <el-table :data="WhRecInfos" style="width: auto" border stripe>
        <el-table-column prop="batchNo" label="批次号" width="80px">
        </el-table-column>
        <el-table-column prop="bankNo" label="签约银行代码" width="50px">
        </el-table-column>
        <el-table-column prop="recDate" label="对账日期"></el-table-column>
        <el-table-column prop="recTime" label="对账时间"></el-table-column>
        <el-table-column
          prop="recFileName"
          label="对账文件名"
        ></el-table-column>
        <el-table-column prop="recStatus" label="对账状态">
          <template scope="scope">
            <!--把table里面的内容赋值为scope-->
            <span v-for="option in payStatuss">
              <span v-if="scope.row.recStatus == option.value">{{
                option.label
              }}</span>
            </span>
          </template>
        </el-table-column>
        <el-table-column prop="recAmt" label="对账金额"></el-table-column>
        <el-table-column prop="sumAmt" label="汇总金额"></el-table-column>
        <el-table-column prop="recCount" label="对账笔数"></el-table-column>
        <el-table-column prop="errCount" label="错帐数"></el-table-column>
        <el-table-column prop="errSum" label="错帐金额"></el-table-column>
        <el-table-column prop="remark" label="备注"></el-table-column>
        <el-table-column prop="oper" label="操作" width="180px">
          <template slot-scope="scope">
            <el-button type="primary" icon="el-icon-download" size="mini"
              @click="handleQuery(scope.$index, scope.row)">下载对账文件</el-button>
          </template>
        </el-table-column>
      </el-table>
      <!-- 分页区域 -->
      <el-pagination
        @size-change="handleSizeChange"
        @current-change="handleCurrentChange"
        :current-page="queryInfo.pagenum"
        :page-sizes="[1, 2, 5, 10]"
        :page-size="queryInfo.pagesize"
        layout="total, sizes, prev, pager, next, jumper"
        :total="queryInfo.pagecount"
      >
      </el-pagination>
    </div>

    <el-dialog
      title="地图定位"
      :visible.sync="showLocation"
      width="1000px"
      append-to-body
    >
      <mymap v-on:listenToMap="showMapInformation"></mymap>
      <div slot="footer" class="dialog-footer">
        <el-button type="primary" @click="editLocationDialogClosed()"
          >确定</el-button
        >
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
      //status
      payStatuss: [
        {
          label: "成功",
          value: "00",
        },
        {
          label: "失败",
          value: "01",
        },
        {
          label: "未决",
          value: "02",
        },
      ],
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
      idTypes: [
        {
          value: "0",
          label: "身份证",
        },
        {
          value: "1",
          label: "护照",
        },
        {
          value: "2",
          label: "军官证",
        },
        {
          value: "3",
          label: "士兵证",
        },
        {
          value: "4",
          label: "港澳台居民来往通行证",
        },
        {
          value: "5",
          label: "临时身份证",
        },
        {
          value: "6",
          label: "户口本",
        },
        {
          value: "7",
          label: "其他",
        },
        {
          value: "9",
          label: "警官证",
        },
        {
          value: "12",
          label: "外国人永久居留证",
        },
      ],
      prtlStatuss: [
        {
          value: "0",
          label: "未生效",
        },
        {
          value: "1",
          label: "已生效",
        },
        {
          value: "2",
          label: "过期",
        },
        {
          value: "3",
          label: "作废",
        },
        {
          value: "4",
          label: "待短信确认",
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
        batchNo: "11041000000596",
        bankNo: "102-工商银行",
        recDate: "2023-01-02",
        recTime: "01:00:00",
        recFileName: "REC202301020100000001.txt",
        recStatus: "00",
        acctName: "小曦",
        mobile: "15812000211",
        recAmt: 2000000,
        sumAmt: 2000000,
        recCount: 23333,
        errCount: 0,
        errSum: 0,
        remark: "",
        pagenum: 1, //当前的页数
        pagesize: 10, //每页的数量
        pagecount: 1, //
      },
      editDisable: false,
      dialogTitle: "提示框",
      WhRecInfos: [], //分页后数据
      WhRecInfos_demo: [
        //假数据
        {
          batchNo: "11041000000596",
          bankNo: "102-工商银行",
          recDate: "2023-01-02",
          recTime: "01:00:00",
          recFileName: "REC202301020100000001.txt",
          recStatus: "00",
          acctName: "小曦",
          mobile: "15812000211",
          recAmt: 2000000,
          sumAmt: 2000000,
          recCount: 23333,
          errCount: 0,
          errSum: 0,
          remark: "",
        },
        {
          batchNo: "11041000000596",
          bankNo: "102-工商银行",
          recDate: "2023-01-02",
          recTime: "01:00:00",
          recFileName: "REC202301020100000001.txt",
          recStatus: "00",
          acctName: "小曦",
          mobile: "15812000211",
          recAmt: 2000000,
          sumAmt: 2000000,
          recCount: 23333,
          errCount: 0,
          errSum: 0,
          remark: "",
        },
        {
          batchNo: "11041000000596",
          bankNo: "102-工商银行",
          recDate: "2023-01-02",
          recTime: "01:00:00",
          recFileName: "REC202301020100000001.txt",
          recStatus: "00",
          acctName: "小曦",
          mobile: "15812000211",
          recAmt: 2000000,
          sumAmt: 2000000,
          recCount: 23333,
          errCount: 0,
          errSum: 0,
          remark: "",
        },
        {
          batchNo: "11041000000596",
          bankNo: "102-工商银行",
          recDate: "2023-01-02",
          recTime: "01:00:00",
          recFileName: "REC202301020100000001.txt",
          recStatus: "00",
          acctName: "小曦",
          mobile: "15812000211",
          recAmt: 2000000,
          sumAmt: 2000000,
          recCount: 23333,
          errCount: 0,
          errSum: 0,
          remark: "",
        },
        {
          batchNo: "11041000000596",
          bankNo: "102-工商银行",
          recDate: "2023-01-02",
          recTime: "01:00:00",
          recFileName: "REC202301020100000001.txt",
          recStatus: "00",
          acctName: "小曦",
          mobile: "15812000211",
          recAmt: 2000000,
          sumAmt: 2000000,
          recCount: 23333,
          errCount: 0,
          errSum: 0,
          remark: "",
        },
        {
          batchNo: "11041000000596",
          bankNo: "102-工商银行",
          recDate: "2023-01-02",
          recTime: "01:00:00",
          recFileName: "REC202301020100000001.txt",
          recStatus: "00",
          acctName: "小曦",
          mobile: "15812000211",
          recAmt: 2000000,
          sumAmt: 2000000,
          recCount: 23333,
          errCount: 0,
          errSum: 0,
          remark: "",
        },
      ],
      editDialogVisible: false,
      editWhRecForm: {},
      editWhRecFormRules: {
        //校验规则编写
        email: [
          { requested: true, message: "请输入邮箱", trigger: "blur" },
          { validator: checkEmail, trigger: "blur" },
        ],
        mobile: [
          { requested: true, message: "请输入手机号", trigger: "blur" },
          { validator: checkMobile, trigger: "blur" },
        ],
        WhRecId: [
          { required: true, message: "请输入接水点代号", trigger: "blur" },
        ],
        WhRecAddr: [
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
  created() {},
  methods: {
    change() {
      this.$forceUpdate(); //强制刷新
    },
    getWhRecsList() {
      //在前端分页代码
      console.log(this.WhRecInfos_demo);
      let begin = (this.queryInfo.pagenum - 1) * this.queryInfo.pagesize;
      let end = this.queryInfo.pagenum * this.queryInfo.pagesize;
      this.WhRecInfos = this.WhRecInfos_demo.slice(begin, end);
      this.queryInfo.pagecount = this.WhRecInfos_demo.length;
      //   console.log(this.WhRecInfos_demo.length, this.queryInfo.pagesize, this.queryInfo.pagecount,Math.ceil(this.queryInfo.pagecount));
    },
    queryWhRecsList(obj) {
      this.getWhRecsList();
    },
    handleEdit(index, row) {
      console.log(
        "操作第" + index + "个目录:",
        "\n数据为WhRecInfos" + this.WhRecInfos[index].userId
      );
      this.editWhRecForm = this.WhRecInfos[index];
      this.showEditDialog();
      this.editDisable = false;
      this.dialogTitle = "修改接水点信息";
    },
    handleQuery(index, row) {
      console.log(
        "查看第" + index + "个目录:",
        "\n数据为WhRecInfos" + this.WhRecInfos[index].userId
      );
      this.editWhRecForm = this.WhRecInfos[index];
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
      this.getWhRecsList();
    },
    //监听 页码值 改变的事件
    handleCurrentChange(newPage) {
      console.log(newPage);
      this.queryInfo.pagenum = newPage; //重新指定当前页
      this.getWhRecsList();
    },
    editDialogClosed() {
      this.$refs.editWhRecFormRef.resetFields();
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
    queryInfo_WhRecAddr() {
      this.queryInfo.WhRecAddr = this.address;
    },
    editWhRecForm_WhRecAddr() {
      this.editWhRecForm.WhRecAddr = this.address;
    },
    editWhRecForm_wMeterAddr() {
      this.editWhRecForm.wMeterAddr = this.address;
    },
    editWhRecForm_payAddr() {
      this.editWhRecForm.payAddr = this.address;
    },
    editWhRecForm_countAddr() {
      this.editWhRecForm.countAddr = this.address;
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
