<template slot-scope="scope">
  <div class="merchant_view_box">
    <!-- 页首导航 -->
    <el-breadcrumb separator-class="el-icon-arrow-right">
      <el-breadcrumb-item :to="{ path: '/monitor' }">首页</el-breadcrumb-item>
      <el-breadcrumb-item>收费管理</el-breadcrumb-item>
      <el-breadcrumb-item>缴费管理</el-breadcrumb-item>
      <el-breadcrumb-item>第三方平台代扣</el-breadcrumb-item>
      <el-breadcrumb-item>签约记录查询</el-breadcrumb-item>
    </el-breadcrumb>
    <!-- 卡片视图 -->

    <el-tabs v-model="activeName" @tab-click="handleClick">
      <el-tab-pane label="平台签约" name="first">
        <div class="merchant-card">
          <el-form :mode="this.queryInfo" label-width="80px">
            <el-row :gutter="25"
              ><!-- gutter是指定每个分栏的间隔 -->
              <el-col :span="7">
                <el-form-item label="项目编号" style="tpite-space: nowrap">
                  <el-input
                    placeholder="请输入内容"
                    v-model="queryInfo.projectId"
                  >
                  </el-input>
                </el-form-item>
              </el-col>
              <el-col :span="7">
                <el-form-item label="第三方平台">
                  <el-input
                    placeholder="第三方平台"
                    v-model="queryInfo.channelNo"
                  >
                  </el-input>
                </el-form-item>
              </el-col>
              <el-col :span="7">
                <el-form-item label="应用编号">
                  <el-input placeholder="应用编号" v-model="queryInfo.appId">
                  </el-input>
                </el-form-item>
              </el-col>
              <el-col :span="7">
                <el-form-item label="协议编号">
                  <el-input
                    placeholder="协议编号"
                    v-model="queryInfo.agreementId"
                  >
                  </el-input>
                </el-form-item>
              </el-col>
              <el-col :span="7">
                <el-form-item label="查询范围"
                  ><!--查询标签-->
                  <el-date-picker
                    v-model="queryInfo.queryDate"
                    type="datetimerange"
                    align="right"
                    start-placeholder="开始日期"
                    end-placeholder="结束日期"
                    :default-time="['12:00:00', '08:00:00']"
                  >
                  </el-date-picker>
                </el-form-item>
              </el-col>
              <el-col :span="6">
                <el-button type="primary" @click="queryTpSearchsList(this)"
                  >查询</el-button
                >
              </el-col>
            </el-row>
          </el-form>
          <el-table :data="TpSearchInfos" style="width: auto" border stripe>
            <el-table-column prop="projectId" label="项目编号">
            </el-table-column>
            <el-table-column
              prop="channelNo"
              label="第三方平台"
            ></el-table-column>
            <el-table-column prop="appId" label="应用编号"> </el-table-column>
            <el-table-column
              prop="agreementId"
              label="协议编号"
            ></el-table-column>
            <el-table-column prop="status" label="协议状态">
              <template slot-scope="scope"
                ><!--把table里面的内容赋值为scope-->
                <span v-for="option in prtlStatuss">
                  <span v-if="scope.row.status == option.value">{{
                    option.label
                  }}</span>
                </span>
              </template></el-table-column
            >
            <el-table-column
              prop="prtlStartDate"
              label="协议开始日期"
            ></el-table-column>
            <el-table-column
              prop="prtlEndDate"
              label="协议终止日期"
            ></el-table-column>
            <el-table-column prop="encryptType" label="加密方式">
              <template slot-scope="scope"
                ><!--把table里面的内容赋值为scope-->
                <span v-for="option in encryptTypes">
                  <span v-if="scope.row.encryptType == option.value">{{
                    option.label
                  }}</span>
                </span>
              </template>
            </el-table-column>
            <el-table-column prop="encryptFile" label="密钥文件">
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
      </el-tab-pane>
      <el-tab-pane label="用户签约" name="second">
        <div class="merchant-card">
          <el-form :mode="this.queryInfo2" label-width="80px">
            <el-row :gutter="25"
              ><!-- gutter是指定每个分栏的间隔 -->
              <el-col :span="7">
                <el-form-item label="平台代扣协议" style="tpite-space: nowrap">
                  <el-input
                    placeholder="请输入内容"
                    v-model="queryInfo2.agreementId"
                  >
                  </el-input>
                </el-form-item>
              </el-col>
              <el-col :span="7">
                <el-form-item label="水务代扣协议" style="tpite-space: nowrap">
                  <el-input
                    placeholder="请输入内容"
                    v-model="queryInfo2.outAgreementId"
                  >
                  </el-input>
                </el-form-item>
              </el-col>
              <el-col :span="7">
                <el-form-item label="第三方平台">
                  <el-input
                    placeholder="第三方平台"
                    v-model="queryInfo2.channelNo"
                  >
                  </el-input>
                </el-form-item>
              </el-col>
              <el-col :span="7">
                <el-form-item label="用户编号">
                  <el-input placeholder="用户编号" v-model="queryInfo2.userId">
                  </el-input>
                </el-form-item>
              </el-col>
              <el-col :span="7">
                <el-form-item label="用户名称">
                  <el-input placeholder="用户名称" v-model="queryInfo2.username">
                  </el-input>
                </el-form-item>
              </el-col>
              <el-col :span="7">
                <el-form-item label="地址">
                  <el-input placeholder="地址" v-model="queryInfo2.address">
                  </el-input>
                </el-form-item>
              </el-col>
              <el-col :span="7">
                <el-form-item label="联系方式">
                  <el-input placeholder="联系方式" v-model="queryInfo2.phone">
                  </el-input>
                </el-form-item>
              </el-col>
              <el-col :span="7">
                <el-form-item label="支付方式">
                  <el-select v-model="queryInfo2.payConfig">
                    <el-option
                      v-for="payConfig in payConfigs"
                      :key="payConfig.value"
                      :label="payConfig.label"
                      :value="payConfig.value"
                    />
                  </el-select>
                </el-form-item>
              </el-col>
              <el-col :span="7">
                <el-form-item label="查询范围"
                  ><!--查询标签-->
                  <el-date-picker
                    v-model="queryInfo.queryDate"
                    type="datetimerange"
                    align="right"
                    start-placeholder="开始日期"
                    end-placeholder="结束日期"
                    :default-time="['12:00:00', '08:00:00']"
                  >
                  </el-date-picker>
                </el-form-item>
              </el-col>
              <el-col :span="6">
                <el-button type="primary" @click="queryTpSearchsList2(this)"
                  >查询</el-button
                >
              </el-col>
            </el-row>
          </el-form>
          <el-table :data="TpSearchInfos2" style="width: auto" border stripe>
            <el-table-column prop="agreementId" label="代扣协议ID">
            </el-table-column>
            <el-table-column
              prop="channelNo"
              label="第三方平台"
            ></el-table-column>
            <el-table-column prop="userId" label="用户编号"> </el-table-column>
            <el-table-column
              prop="username"
              label="用户名称"
            ></el-table-column>
            <el-table-column
              prop="address"
              label="地址"
            ></el-table-column>
            <el-table-column
              prop="phone"
              label="联系方式"
            ></el-table-column>
            <el-table-column
              prop="signDate"
              label="签约时间"
            ></el-table-column>
            <el-table-column prop="status" label="协议状态">
              <template slot-scope="scope"
                ><!--把table里面的内容赋值为scope-->
                <span v-for="option in prtlStatuss">
                  <span v-if="scope.row.status == option.value">{{
                    option.label
                  }}</span>
                </span>
              </template></el-table-column
            >
            <el-table-column
              prop="prtlStartDate"
              label="协议开始日期"
            ></el-table-column>
            <el-table-column
              prop="prtlEndDate"
              label="协议终止日期"
            ></el-table-column>
          </el-table>
          <!-- 分页区域 -->
          <el-pagination
            @size-change="handleSizeChange2"
            @current-change="handleCurrentChange2"
            :current-page="queryInfo2.pagenum"
            :page-sizes="[1, 2, 5, 10]"
            :page-size="queryInfo2.pagesize"
            layout="total, sizes, prev, pager, next, jumper"
            :total="queryInfo2.pagecount"
          >
          </el-pagination>
        </div>
      </el-tab-pane>
    </el-tabs>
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
      activeName: "first",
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
      encryptTypes: [
        {
          value: "01",
          label: "RSA证书加密",
        },
        {
          value: "02",
          label: "SM2证书加密",
        },
        {
          value: "03",
          label: "SM4证书加密",
        },
        {
          value: "04",
          label: "3DES证书加密",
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
        projectId: "PJ110011041000000596",
        channelNo: "1-支付宝",
        appId: "1224123123",
        agreementId: "888810222",
        prtlStartDate: "2021-01-01",
        prtlEndDate: "2024-01-01",
        status: "1",
        version: "1.0",
        backup1: "",
        encryptType: "01",
        encryptFile: "encryptFile_20230202",
        pagenum: 1, //当前的页数
        pagesize: 10, //每页的数量
        pagecount: 1, //
      },
      queryInfo2: {
        channelNo: "1-支付宝",
        agreementId: "888810222",
        prtlStartDate: "2021-01-01",
        prtlEndDate: "2024-01-01",
        userId:'110001',
        username:'王丹',
        address:"上海市普陀区金沙江路 1518 弄",
        phone:'18185019213',
        payConfig:'01',
        outAgreementId:'123123',
        status: "1",
        backup1: "",
        pagenum: 1, //当前的页数
        pagesize: 10, //每页的数量
        pagecount: 1, //
      },
      editDisable: false,
      dialogTitle: "提示框",
      TpSearchInfos: [], //分页后数据
      TpSearchInfos_demo: [
        //假数据
        {
          projectId: "PJ110011041000000596",
          channelNo: "888810222",
          appId: "1-支付宝",
          agreementId: "888810222",
          prtlStartDate: "2021-01-01",
          prtlEndDate: "2024-01-01",
          status: "1",
          version: "1.0",
          backup1: "",
          encryptType: "01",
          encryptFile: "encryptFile_20230202",
        },
        {
          projectId: "PJ110011041000000596",
          channelNo: "888810222",
          appId: "1-支付宝",
          agreementId: "888810222",
          prtlStartDate: "2021-01-01",
          prtlEndDate: "2024-01-01",
          status: "1",
          version: "1.0",
          backup1: "",
          encryptType: "01",
          encryptFile: "encryptFile_20230202",
        },
        {
          projectId: "PJ110011041000000596",
          channelNo: "888810222",
          appId: "1-支付宝",
          agreementId: "888810222",
          prtlStartDate: "2021-01-01",
          prtlEndDate: "2024-01-01",
          status: "1",
          version: "1.0",
          backup1: "",
          encryptType: "01",
          encryptFile: "encryptFile_20230202",
        },
        {
          projectId: "PJ110011041000000596",
          channelNo: "888810222",
          appId: "1-支付宝",
          agreementId: "888810222",
          prtlStartDate: "2021-01-01",
          prtlEndDate: "2024-01-01",
          status: "1",
          version: "1.0",
          backup1: "",
          encryptType: "01",
          encryptFile: "encryptFile_20230202",
        },
      ],
      TpSearchInfos2: [], //分页后数据
      TpSearchInfos_demo2: [
        {
          channelNo: "1-支付宝",
        agreementId: "888810222",
        prtlStartDate: "2021-01-01",
        prtlEndDate: "2024-01-01",
        signDate:"2021-01-01 18:02:00",
        userId:'110001',
        username:'王丹',
        address:"上海市普陀区金沙江路 1518 弄",
        phone:'18185019213',
        payConfig:'01',
        outAgreementId:'123123',
        status: "1",
        backup1: "",
        },
        {
          channelNo: "1-支付宝",
        agreementId: "888810222",
        prtlStartDate: "2021-01-01",
        prtlEndDate: "2024-01-01",
        userId:'110001',
        signDate:"2021-01-01 18:02:00",
        username:'王丹',
        address:"上海市普陀区金沙江路 1518 弄",
        phone:'18185019213',
        payConfig:'01',
        outAgreementId:'123123',
        status: "1",
        backup1: "",
        },
        {
          channelNo: "1-支付宝",
        agreementId: "888810222",
        prtlStartDate: "2021-01-01",
        prtlEndDate: "2024-01-01",
        signDate:"2021-01-01 18:02:00",
        userId:'110001',
        username:'王丹',
        address:"上海市普陀区金沙江路 1518 弄",
        phone:'18185019213',
        payConfig:'01',
        outAgreementId:'123123',
        status: "1",
        backup1: "",
        },
      ],

      editDialogVisible: false,
      editTpSearchForm: {},
      editTpSearchFormRules: {
        //校验规则编写
        email: [
          { requested: true, message: "请输入邮箱", trigger: "blur" },
          { validator: checkEmail, trigger: "blur" },
        ],
        mobile: [
          { requested: true, message: "请输入手机号", trigger: "blur" },
          { validator: checkMobile, trigger: "blur" },
        ],
        TpSearchId: [
          { required: true, message: "请输入接水点代号", trigger: "blur" },
        ],
        TpSearchAddr: [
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
    getTpSearchsList() {
      //在前端分页代码
      console.log(this.TpSearchInfos_demo);
      let begin = (this.queryInfo.pagenum - 1) * this.queryInfo.pagesize;
      let end = this.queryInfo.pagenum * this.queryInfo.pagesize;
      this.TpSearchInfos = this.TpSearchInfos_demo.slice(begin, end);
      this.queryInfo.pagecount = this.TpSearchInfos_demo.length;
      //   console.log(this.TpSearchInfos_demo.length, this.queryInfo.pagesize, this.queryInfo.pagecount,Math.ceil(this.queryInfo.pagecount));
    },
    queryTpSearchsList(obj) {
      this.getTpSearchsList();
    },
    handleEdit(index, row) {
      console.log(
        "操作第" + index + "个目录:",
        "\n数据为TpSearchInfos" + this.TpSearchInfos[index].userId
      );
      this.editTpSearchForm = this.TpSearchInfos[index];
      this.showEditDialog();
      this.editDisable = false;
      this.dialogTitle = "修改接水点信息";
    },
    handleQuery(index, row) {
      console.log(
        "查看第" + index + "个目录:",
        "\n数据为TpSearchInfos" + this.TpSearchInfos[index].userId
      );
      this.editTpSearchForm = this.TpSearchInfos[index];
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
      this.getTpSearchsList();
    },
    //监听 页码值 改变的事件
    handleCurrentChange(newPage) {
      console.log(newPage);
      this.queryInfo.pagenum = newPage; //重新指定当前页
      this.getTpSearchsList();
    },



    getTpSearchsList2() {
      //在前端分页代码
      console.log(this.TpSearchInfos_demo2);
      let begin = (this.queryInfo2.pagenum - 1) * this.queryInfo2.pagesize;
      let end = this.queryInfo2.pagenum * this.queryInfo2.pagesize;
      this.TpSearchInfos2 = this.TpSearchInfos_demo2.slice(begin, end);
      this.queryInfo2.pagecount = this.TpSearchInfos_demo2.length;
      //   console.log(this.TpSearchInfos_demo.length, this.queryInfo.pagesize, this.queryInfo.pagecount,Math.ceil(this.queryInfo.pagecount));
    },
    queryTpSearchsList2(obj) {
      this.getTpSearchsList2();
    },
    handleEdit2(index, row) {
      console.log(
        "操作第" + index + "个目录:",
        "\n数据为TpSearchInfos" + this.TpSearchInfos[index].userId
      );
      this.editTpSearchForm2 = this.TpSearchInfos2[index];
      this.showEditDialog2();
      this.editDisable2 = false;
      this.dialogTitle2 = "修改接水点信息";
    },
    handleQuery2(index, row) {
      console.log(
        "查看第" + index + "个目录:",
        "\n数据为TpSearchInfos" + this.TpSearchInfos2[index].userId
      );
      this.editTpSearchForm2 = this.TpSearchInfos2[index];
      this.showEditDialog2();
      this.editDisable2 = true;
      this.dialogTitle2 = "查询接水点信息";
    },
    handleDelete2(index, row) {
      console.log("删除第" + index + "个目录");
    },

    handleSizeChange2(newSize) {
      console.log(newSize);
      this.queryInfo2.pagesize = newSize; //重新指定每页数据量
      this.getTpSearchsList2();
    },
    //监听 页码值 改变的事件
    handleCurrentChange2(newPage) {
      console.log(newPage);
      this.queryInfo2.pagenum = newPage; //重新指定当前页
      this.getTpSearchsList2();
    },

    editDialogClosed() {
      this.$refs.editTpSearchFormRef.resetFields();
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
    queryInfo_TpSearchAddr() {
      this.queryInfo.TpSearchAddr = this.address;
    },
    editTpSearchForm_TpSearchAddr() {
      this.editTpSearchForm.TpSearchAddr = this.address;
    },
    editTpSearchForm_wMeterAddr() {
      this.editTpSearchForm.wMeterAddr = this.address;
    },
    editTpSearchForm_payAddr() {
      this.editTpSearchForm.payAddr = this.address;
    },
    editTpSearchForm_countAddr() {
      this.editTpSearchForm.countAddr = this.address;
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
