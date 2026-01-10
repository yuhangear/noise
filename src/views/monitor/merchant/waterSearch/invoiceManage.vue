<template slot-scope="scope">
  <div class="merchant_view_box">
    <!-- 页首导航 -->
    <el-breadcrumb separator-class="el-icon-arrow-right">
      <el-breadcrumb-item :to="{ path: '/monitor' }">首页</el-breadcrumb-item>
      <el-breadcrumb-item>收费管理</el-breadcrumb-item>
      <el-breadcrumb-item>发票开具查询</el-breadcrumb-item>
    </el-breadcrumb>
    <!-- 卡片视图 -->
    <div class="merchant-card">
      <el-form :mode="this.queryInfo" label-width="80px">
        <el-row :gutter="25"><!-- gutter是指定每个分栏的间隔 -->
          <el-col :span="7">
            <el-form-item label="机器编号" style="white-space: nowrap">
              <el-input placeholder="请输入内容" v-model="queryInfo.mNo">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="发票代码" style="white-space: nowrap">
              <el-input placeholder="请输入内容" v-model="queryInfo.invoiceCod">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="发票号码" style="white-space: nowrap">
              <el-input placeholder="请输入内容" v-model="queryInfo.invoiceNo">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="购买方名称" style="white-space: nowrap">
              <el-input placeholder="请输入内容" v-model="queryInfo.payerName">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="购买方联系方式" style="white-space: nowrap">
              <el-input placeholder="请输入内容" v-model="queryInfo.payerPhone">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="开票日期"><!--查询标签-->
              <el-date-picker v-model="queryInfo.queryDate" type="datetimerange" align="right" start-placeholder="开始日期"
                end-placeholder="结束日期" :default-time="['12:00:00', '08:00:00']">
              </el-date-picker>
            </el-form-item>
          </el-col>
          <el-col :span="3">
            <el-button type="primary" @click="queryConnectsList(this)">查询</el-button>
          </el-col>
        </el-row>
      </el-form>
      <el-table :data="invoiceInfos" style="width: auto" border stripe>
        <el-table-column prop="mNo" label="机器编号"> </el-table-column>
        <el-table-column prop="invoiceCode" label="发票代码"></el-table-column>
        <el-table-column prop="invoiceNo" label="发票号码"></el-table-column>
        <el-table-column prop="openDate" label="开票日期"></el-table-column>
        <el-table-column prop="payerName" label="购买方名称"> </el-table-column>
        <el-table-column prop="payerPhone" label="购买方联系方式"></el-table-column>
        <el-table-column prop="oper" label="操作" width="230px">
          <template slot-scope="scope">
            <el-button type="primary" icon="el-icon-search" size="mini"
              @click="invoiceQuery(scope.$index, scope.row)"></el-button>
            <el-button type="primary" icon="el-icon-download" size="mini"
              @click="invoiceDownload(scope.$index, scope.row)"></el-button>
          </template>
        </el-table-column>
      </el-table>
      <!-- 分页区域 -->
      <el-pagination @size-change="handleSizeChange" @current-change="handleCurrentChange"
        :current-page="queryInfo.pagenum" :page-sizes="[1, 2, 5, 10]" :page-size="queryInfo.pagesize"
        layout="total, sizes, prev, pager, next, jumper" :total="queryInfo.pagecount">
      </el-pagination>
    </div>
    <el-dialog :title="dialogTitle" :visible.sync="editDialogVisible" width="40%" :close-on-click-model="false"
      style="text-align: center; align-items: center">
      <el-form ref="invoiceForm" :model="invoiceForm">
        <el-descriptions class="margin-top" :column="2" :size="size" border>
          <el-descriptions-item span="1">
            <template slot="label">
              <i class="el-icon-user"></i>
              发票类型
            </template>
            {{ invoiceForm.invoiceType }}
          </el-descriptions-item>
          <el-descriptions-item span="1">
            <template slot="label">
              <i class="el-icon-user"></i>
              机器编号
            </template>
            {{ invoiceForm.mNo }}
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-user"></i>
              发票代码
            </template>
            {{ invoiceForm.invoiceCode }}
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-user"></i>
              发票号码
            </template>
            {{ invoiceForm.invoiceNo }}
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-user"></i>
              开票日期
            </template>
            {{ invoiceForm.openDate }}
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-user"></i>
              购买方名称
            </template>
            {{ invoiceForm.payerName }}
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-user"></i>
              购买方地址
            </template>
            {{ invoiceForm.payerAddress }}
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-user"></i>
              购买方联系方式
            </template>
            {{ invoiceForm.payerPhone }}
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-user"></i>
              购买方纳税人识别号
            </template>
            {{ invoiceForm.payertaxNo }}
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-user"></i>
              购买方开户行
            </template>
            {{ invoiceForm.payerBank }}
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-user"></i>
              购买方账号
            </template>
            {{ invoiceForm.payerAccount }}
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-user"></i>
              销售方名称
            </template>
            {{ invoiceForm.payeeName }}
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-user"></i>
              销售方纳税人识别号
            </template>
            {{ invoiceForm.payeetaxNo }}
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-user"></i>
              销售方地址
            </template>
            {{ invoiceForm.payeeAddress }}
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-user"></i>
              销售方电话
            </template>
            {{ invoiceForm.payeePhone }}
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-user"></i>
              销售方开户行
            </template>
            {{ invoiceForm.payeeBank }}
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-user"></i>
              销售方账号
            </template>
            {{ invoiceForm.payeeAccount }}
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-user"></i>
              收款人
            </template>
            {{ invoiceForm.payeer }}
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-user"></i>
              复合人
            </template>
            {{ invoiceForm.reviewer }}
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-user"></i>
              开票人
            </template>
            {{ invoiceForm.openAcounter }}
          </el-descriptions-item>
          <el-descriptions-item>
            <template slot="label">
              <i class="el-icon-user"></i>
              下载次数
            </template>
            {{ invoiceForm.downCount }}
          </el-descriptions-item>
        </el-descriptions>
        <el-table :data="invoiceForm.serviceForm" style="width: auto;min-height: auto;" border>
          <el-table-column prop="serviceName" label="服务名称"> </el-table-column>
          <el-table-column prop="size" label="规格型号"></el-table-column>
          <el-table-column prop="unit" label="单位"></el-table-column>
          <el-table-column prop="count" label="数量"></el-table-column>
          <el-table-column prop="unitPrice" label="单价"> </el-table-column>
          <el-table-column prop="amt" label="金额"> </el-table-column>
          <el-table-column prop="rate" label="税率"></el-table-column>
          <el-table-column prop="rateAmt" label="税额"> </el-table-column>
        </el-table>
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
import mymap from "../myMap.vue";
import axios from 'axios';
export default {
  name: "attractions",
  components: {
    mymap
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

      queryInfo: {
        mNo: '1122312',
        invoiceCode: '2412312',
        invoiceNo: '251231',
        openDate: '2023-03-02',
        payerName: '王虎',
        payerAddress: '上海市普陀区金沙江路 1518 弄',
        payerPhone: '1810225123',
        pagenum: 1, //当前的页数
        pagesize: 10, //每页的数量
        pagecount: 1, //
      },
      test: {
        name: "test1",
      },

      editDisable: false,
      dialogTitle: "提示框",
      invoiceInfos: [], //分页后数据
      invoiceInfos_demo: [
        //假数据
        {
          invoiceType: '个人增值税发票',
          mNo: '1122312',
          invoiceCode: '2412312',
          invoiceNo: '251231',
          openDate: '2023-03-02',
          payerName: '王虎',
          payerAddress: '上海市普陀区金沙江路 1518 弄',
          payerPhone: '1810225123',
          payertaxNo: 's2125c12x',
          payerBank: '工商银行上海分行',
          payerAccount: '62224925110251102',
          serviceForm: [
            {
              serviceName: '*水雪冰*民用水阶梯1',
              size: '',
              unit: '立方米',
              count: '4',
              unitPrice: '2.44',
              amt: '9.76',
              rate: '3%',
              rateAmt: '0.18',

            },
            {
              serviceName: '*水雪冰*民用水',
              size: '',
              unit: '立方米',
              count: '13',
              unitPrice: '1.84',
              amt: '23.98',
              rate: '3%',
              rateAmt: '0.18',

            },
            {
              serviceName: '*水雪冰*污水处理费',
              size: '',
              unit: '立方米',
              count: '17',
              unitPrice: '0.65',
              amt: '11.05',
              rate: '免征',
              rateAmt: '***',

            },
          ],
          payeeName: '上海水务公司',
          payeeAddress: "上海市普陀区金沙江路 1518 弄",
          payeePhone: "021-22421",
          payeetaxNo: '12r12fa231',
          payeeBank: '工商银行上海分行',
          payeeAccount: '177025209321191',
          payeer: '王虎',
          reviewer: '李四',
          openAcounter: '张三',
          downCount: 3,
        },
        {
          invoiceType: '个人增值税发票',
          mNo: '1122312',
          invoiceCode: '2412312',
          invoiceNo: '251231',
          openDate: '2023-03-02',
          payerName: '王虎',
          payerAddress: '上海市普陀区金沙江路 1518 弄',
          payerPhone: '1810225123',
          payertaxNo: 's2125c12x',
          payerBank: '工商银行上海分行',
          payerAccount: '62224925110251102',
          serviceForm: [
            {
              serviceName: '*水雪冰*民用水阶梯1',
              size: '',
              unit: '立方米',
              count: '4',
              unitPrice: '2.44',
              amt: '9.76',
              rate: '3%',
              rateAmt: '0.18',

            },
            {
              serviceName: '*水雪冰*民用水',
              size: '',
              unit: '立方米',
              count: '13',
              unitPrice: '1.84',
              amt: '23.98',
              rate: '3%',
              rateAmt: '0.18',

            },
            {
              serviceName: '*水雪冰*污水处理费',
              size: '',
              unit: '立方米',
              count: '17',
              unitPrice: '0.65',
              amt: '11.05',
              rate: '免征',
              rateAmt: '***',

            },
          ],
          payeeName: '上海水务公司',
          payeeAddress: "上海市普陀区金沙江路 1518 弄",
          payeePhone: "021-22421",
          payeetaxNo: '12r12fa231',
          payeeBank: '工商银行上海分行',
          payeeAccount: '177025209321191',
          payeer: '王虎',
          reviewer: '李四',
          openAcounter: '张三',
          downCount: 3,
        }, {
          invoiceType: '个人增值税发票',
          mNo: '1122312',
          invoiceCode: '2412312',
          invoiceNo: '251231',
          openDate: '2023-03-02',
          payerName: '王虎',
          payerAddress: '上海市普陀区金沙江路 1518 弄',
          payerPhone: '1810225123',
          payertaxNo: 's2125c12x',
          payerBank: '工商银行上海分行',
          payerAccount: '62224925110251102',
          serviceForm: [
            {
              serviceName: '*水雪冰*民用水阶梯1',
              size: '',
              unit: '立方米',
              count: '4',
              unitPrice: '2.44',
              amt: '9.76',
              rate: '3%',
              rateAmt: '0.18',

            },
            {
              serviceName: '*水雪冰*民用水',
              size: '',
              unit: '立方米',
              count: '13',
              unitPrice: '1.84',
              amt: '23.98',
              rate: '3%',
              rateAmt: '0.18',

            },
            {
              serviceName: '*水雪冰*污水处理费',
              size: '',
              unit: '立方米',
              count: '17',
              unitPrice: '0.65',
              amt: '11.05',
              rate: '免征',
              rateAmt: '***',

            },
          ],
          payeeName: '上海水务公司',
          payeeAddress: "上海市普陀区金沙江路 1518 弄",
          payeePhone: "021-22421",
          payeetaxNo: '12r12fa231',
          payeeBank: '工商银行上海分行',
          payeeAccount: '177025209321191',
          payeer: '王虎',
          reviewer: '李四',
          openAcounter: '张三',
          downCount: 3,
        },
      ],
      editDialogVisible: false,
      invoiceForm: {},
      address: "",
    };
  },
  created() { },
  methods: {
    change() {
      this.$forceUpdate(); //强制刷新
    },
    getConnectsList() {
      if(this.$isaxios){
        
      axios.post('/api/waterSearch/getInvoiceForm', this.queryInfo).then(
        res => {
          if (res.status == '200') {
            console.log("请求成功", res)
            this.invoiceInfos =res.data.list;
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

    }else{
      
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

      //在前端分页代码
      let begin = (this.queryInfo.pagenum - 1) * this.queryInfo.pagesize;
      let end = this.queryInfo.pagenum * this.queryInfo.pagesize;
      this.invoiceInfos = this.invoiceInfos_demo.slice(begin, end);
      this.queryInfo.pagecount = this.invoiceInfos_demo.length;
        console.log(this.invoiceInfos_demo.length, this.queryInfo.pagesize, this.queryInfo.pagecount,Math.ceil(this.queryInfo.pagecount));
    
    }
    },
    queryConnectsList(obj) {
      this.getConnectsList();
    },
    handleEdit(index, row) {
      console.log(
        "操作第" + index + "个目录:",
        "\n数据为invoiceInfos" + this.invoiceInfos[index].userId
      );
      this.invoiceForm = this.invoiceInfos[index];
      this.showEditDialog();
      this.editDisable = false;
      this.dialogTitle = "修改接水点信息";
    },
    invoiceQuery(index, row) {
      console.log(
        "查看第" + index + "个目录:",
        "\n数据为invoiceInfos" + this.invoiceInfos[index].userId
      );
      this.invoiceForm = this.invoiceInfos[index];
      this.showEditDialog();
      this.editDisable = true;
      this.dialogTitle = "查询发票信息";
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
      this.$refs.invoiceFormRef.resetFields();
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
    invoiceForm_connectAddr() {
      this.invoiceForm.connectAddr = this.address;
    },
    invoiceForm_wMeterAddr() {
      this.invoiceForm.wMeterAddr = this.address;
    },
    invoiceForm_payAddr() {
      this.invoiceForm.payAddr = this.address;
    },
    invoiceForm_countAddr() {
      this.invoiceForm.countAddr = this.address;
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
