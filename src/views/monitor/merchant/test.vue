<template>
    <div>
        <el-tabs v-model="activeName" >
            <el-tab-pane label="用户管理" name="first">
                <el-radio-group v-model="size">
                    <el-radio label="">默认</el-radio>
                    <el-radio label="medium">中等</el-radio>
                    <el-radio label="small">小型</el-radio>
                    <el-radio label="mini">超小</el-radio>
                </el-radio-group>

                <el-descriptions class="margin-top" :column="2" :size="size" border>
                    <template slot="extra">
                        <el-button type="primary" size="small">操作</el-button>
                    </template>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-user"></i>
                            接水点编号
                        </template>
                        <el-input v-model="editConnectForm.connectId" :disabled="true" required="true"></el-input>
                    </el-descriptions-item>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-mobile-phone"></i>
                            接水点地址
                        </template>
                        <el-input v-model="editConnectForm.connectAddr" :disabled="editDisable" name="connectAddr">
                            <el-button v-if="!editDisable" slot="append" icon="el-icon-location-outline"
                                @click="getLocation('editConnectForm_connectAddr')"></el-button></el-input>
                    </el-descriptions-item>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-mobile-phone"></i>
                            所属分公司
                        </template>
                        <el-input v-model="editConnectForm.branchCompany" :disabled="true"></el-input>
                    </el-descriptions-item>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-location-outline"></i>
                            所属小区
                        </template>
                        <el-input v-model="editConnectForm.plot" :disabled="editDisable"></el-input>
                    </el-descriptions-item>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-tickets"></i>
                            用水类型
                        </template>
                        <el-select v-model="editConnectForm.usedType" :disabled="editDisable" style="width: 100%;">
                            <el-option v-for="usedType in usedTypes" :key="usedType.value" :label="usedType.label"
                                :value="usedType.value" />
                        </el-select>
                    </el-descriptions-item>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-office-building"></i>
                            用水性质
                        </template>
                        <el-select v-model="editConnectForm.usedProp" :disabled="editDisable">
                            <el-option v-for="usedProp in usedProps" :key="usedProp.value" :label="usedProp.label"
                                :value="usedProp.value" />
                        </el-select>
                    </el-descriptions-item>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-office-building"></i>
                            用户编号
                        </template>
                        <el-input v-model="editConnectForm.userId" :disabled="true"></el-input>

                    </el-descriptions-item>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-office-building"></i>
                            用户姓名
                        </template>
                        <el-input v-model="editConnectForm.username" :disabled="editDisable"></el-input>

                    </el-descriptions-item>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-office-building"></i>
                            联系电话
                        </template>
                        <el-input v-model="editConnectForm.phone" :disabled="editDisable">
                        </el-input>
                    </el-descriptions-item>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-office-building"></i>
                            固定电话
                        </template>
                        <el-input v-model="editConnectForm.fixPhone" :disabled="editDisable"></el-input>
                    </el-descriptions-item>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-office-building"></i>
                            是否过户
                        </template>
                        <el-select v-model="editConnectForm.isTransfer" :disabled="editDisable">
                            <el-option v-for="isTransfer in isSimpleBoolean" :key="isTransfer.value"
                                :label="isTransfer.label" :value="isTransfer.value" />
                        </el-select>
                    </el-descriptions-item>

                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-office-building"></i>
                            是否销户
                        </template>
                        <el-select v-model="editConnectForm.isClose" :disabled="editDisable">
                            <el-option v-for="isClose in isSimpleBoolean" :key="isClose.value" :label="isClose.label"
                                :value="isClose.value" />
                        </el-select>
                    </el-descriptions-item>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-office-building"></i>
                            水表编号
                        </template>
                        <el-input v-model="editConnectForm.wMeterId" :disabled="editDisable">
                        </el-input>
                    </el-descriptions-item>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-office-building"></i>
                            水表位置
                        </template>
                        <el-input v-model="editConnectForm.wMeterAddr" :disabled="editDisable"><el-button
                                v-if="!editDisable" slot="append" icon="el-icon-location-outline"
                                @click="getLocation('editConnectForm_wMeterAddr')"></el-button></el-input>

                    </el-descriptions-item>

                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-office-building"></i>
                            水表类型
                        </template>
                        <el-select v-model="editConnectForm.wMeterType" :disabled="editDisable">
                            <el-option v-for="wMeterType in wMeterTypes" :key="wMeterType.value" :label="wMeterType.label"
                                :value="wMeterType.value" />
                        </el-select>
                    </el-descriptions-item>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-office-building"></i>
                            水表口径
                        </template>
                        <el-input v-model="editConnectForm.wMeterSize" :disabled="editDisable"></el-input>

                    </el-descriptions-item>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-office-building"></i>
                            水表性质
                        </template>
                        <el-select v-model="editConnectForm.wMeterProp" :disabled="editDisable">
                            <el-option v-for="wMeterProp in wMeterProps" :key="wMeterProp.value" :label="wMeterProp.label"
                                :value="wMeterProp.value" />
                        </el-select>
                    </el-descriptions-item>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-office-building"></i>
                            水表厂家
                        </template>
                        <el-input v-model="editConnectForm.wMeterManu" :disabled="editDisable"></el-input>

                    </el-descriptions-item>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-office-building"></i>
                            抄表片区
                        </template>
                        <el-input v-model="editConnectForm.meterReadAddr" :disabled="editDisable"></el-input>

                    </el-descriptions-item>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-office-building"></i>
                            抄表区号
                        </template>
                        <el-input v-model="editConnectForm.meterReadId" :disabled="editDisable"></el-input>
                    </el-descriptions-item>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-office-building"></i>
                            是否外包
                        </template>
                        <el-select v-model="editConnectForm.isEpiboly" :disabled="editDisable">
                            <el-option v-for="isEpiboly in isSimpleBoolean" :key="isEpiboly.value" :label="isEpiboly.label"
                                :value="isEpiboly.value" />
                        </el-select>
                    </el-descriptions-item>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-office-building"></i>
                            余额
                        </template>
                        <el-input v-model="editConnectForm.balence" :disabled="editDisable"></el-input>

                    </el-descriptions-item>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-office-building"></i>
                            计量接水点
                        </template>
                        <el-input v-model="editConnectForm.countAddr" :disabled="editDisable"><el-button v-if="!editDisable"
                                slot="append" icon="el-icon-location-outline"
                                @click="getLocation('editConnectForm_countAddr')"></el-button></el-input>

                    </el-descriptions-item>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-office-building"></i>
                            付费接水点
                        </template>
                        <el-input v-model="editConnectForm.payAddr" :disabled="editDisable"><el-button v-if="!editDisable"
                                slot="append" icon="el-icon-location-outline"
                                @click="getLocation('editConnectForm_payAddr')"></el-button></el-input>
                    </el-descriptions-item>

                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-office-building"></i>
                            付费方式
                        </template>
                        <el-select v-model="editConnectForm.payType" :disabled="editDisable">
                            <el-option v-for="payType in payTypes" :key="payType.value" :label="payType.label"
                                :value="payType.value" />
                        </el-select>
                    </el-descriptions-item>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-office-building"></i>
                            开账方式
                        </template>
                        <el-select v-model="editConnectForm.accountType" :disabled="editDisable">
                            <el-option v-for="accountType in accountTypes" :key="accountType.value"
                                :label="accountType.label" :value="accountType.value" />
                        </el-select>
                    </el-descriptions-item>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-office-building"></i>
                            状态
                        </template>
                        <el-select class="el-input" v-model="editConnectForm.status" :disabled="editDisable">
                            <el-option v-for="option in statuss" :key="option.value" :label="option.label"
                                :value="option.value" />
                        </el-select>
                    </el-descriptions-item>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-office-building"></i>
                            注册时间
                        </template>
                        <el-date-picker type="datetime" placeholder="选择日期" v-model="editConnectForm.creatTime"
                            style="width: 100%" disabled="true"></el-date-picker>
                    </el-descriptions-item>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-office-building"></i>
                            更新时间
                        </template>
                        <el-date-picker type="datetime" placeholder="选择日期" v-model="editConnectForm.updTime"
                            style="width: 100%" disabled="true"></el-date-picker>
                    </el-descriptions-item>
                    <el-descriptions-item>
                        <template slot="label">
                            <i class="el-icon-office-building"></i>
                            备注
                        </template>
                        <el-input type="textarea" :autosize="{ minRows: 3, maxRows: 5 }" v-model="editConnectForm.remark"
                            :disabled="editDisable"></el-input>
                    </el-descriptions-item>
                </el-descriptions>

                <el-dialog title="地图定位" :visible.sync="showLocation" width="1000px" append-to-body>
                    <mymap v-on:listenToMap="showMapInformation"></mymap>
                    <div slot="footer" class="dialog-footer">
                        <el-button type="primary" @click="editLocationDialogClosed()">确定</el-button>
                        <!-- <el-button type="primary" v-on:click="editLocationDialogClosed2()">确定</el-button> -->
                        <el-button @click="showLocation = false">取消</el-button>
                    </div>
                </el-dialog>
            </el-tab-pane>
            <el-tab-pane label="配置管理" name="second">配置管理</el-tab-pane>
            <el-tab-pane label="角色管理" name="third">角色管理</el-tab-pane>
            <el-tab-pane label="定时任务补偿" name="fourth">定时任务补偿</el-tab-pane>

        </el-tabs>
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
            locationInput: 'test',
            eventList: [
                {
                    event: "change",
                    eventName: "changeName",
                },
                {
                    event: "change",
                    eventName: "changeName"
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
                connectAddr: "",
                userId: "",
                username: "",
                pagenum: 1, //当前的页数
                pagesize: 10, //每页的数量
                pagecount: 1, //
            },
            editDisable: false,
            dialogTitle: "提示框",
            connectInfos: [], //分页后数据
            connectInfos_demo: [
                //假数据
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
            size: '',
            editConnectForm: {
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
            editConnectFormRules: {//校验规则编写
                email: [
                    { requested: true, message: "请输入邮箱", trigger: "blur" },
                    { validator: checkEmail, trigger: "blur" },
                ],
                mobile: [
                    { requested: true, message: "请输入手机号", trigger: "blur" },
                    { validator: checkMobile, trigger: "blur" },
                ],
                connectId: [
                    { required: true, message: '请输入接水点代号', trigger: 'blur' }
                ],
                connectAddr: [
                    { required: true, message: '请输入接水点地址', trigger: 'blur' }
                ],
                branchCompany: [
                    { required: true, message: '请输入所属分公司', trigger: 'blur' }
                ],
                plot: [
                    { required: true, message: '请输入所属小区', trigger: 'blur' }
                ],
                usedType: [
                    { required: true, message: '请输入用水类型', trigger: 'change' }
                ],
                usedProp: [
                    { required: true, message: '请输入用水类型', trigger: 'change' }
                ],
                userId: [
                    { required: true, message: '请输入用户编号', trigger: 'blur' }
                ],
                username: [
                    { required: true, message: '请输入用户名称', trigger: 'blur' }
                ],
                phone: [
                    { required: true, message: "请输入手机号", validator: checkMobile, trigger: "blur" }
                ],
                fixPhone: [
                    { required: true, message: '请输入固定电话', trigger: 'blur' }
                ],
                isTransfer: [
                    { required: true, message: '请选择是否过户', trigger: 'change' }
                ],
                isClose: [
                    { required: true, message: '请选择是否销户', trigger: 'change' }
                ],
                wMeterId: [
                    { required: true, message: '请输入水表编号', trigger: 'blur' }
                ],
                wMeterAddr: [
                    { required: true, message: '请输入水表位置', trigger: 'blur' }
                ],
                wMeterType: [
                    { required: true, message: '请输入水表类型', trigger: 'change' }
                ],
                wMeterSize: [
                    { required: true, message: '请输入水表口径', trigger: 'blur' }
                ],
                wMeterProp: [
                    { required: true, message: '请输入水表性质', trigger: 'blur' }
                ],
                wMeterManu: [
                    { required: true, message: '请输入水表厂家', trigger: 'blur' }
                ],
                meterReadAddr: [
                    { required: true, message: '请输入抄表片区', trigger: 'blur' }
                ],
                meterReadId: [
                    { required: true, message: '请输入抄表区号', trigger: 'blur' }
                ],
                isEpiboly: [
                    { required: true, message: '请选择是否外包', trigger: 'change' }
                ],
                balence: [
                    { required: true, type: 'number', message: '请输入余额', trigger: 'blur' }
                ],
                countAddr: [
                    { required: true, message: '请输入计量接水点', trigger: 'blur' }
                ],
                payAddr: [
                    { required: true, message: '请输入付费接水点', trigger: 'blur' }
                ],
                payType: [
                    { required: true, message: '请选择付费方式', trigger: 'change' }
                ],
                accountType: [
                    { required: true, message: '请选择开账方式', trigger: 'blur' }
                ],
                status: [
                    { required: true, message: '请选择状态', trigger: 'change' }
                ],
                creatTime: [
                    { required: true, type: 'Date', message: '请输入创建时间', trigger: 'blur' }
                ],
                updTime: [
                    { required: true, type: 'Date', message: '请输入更新时间', trigger: 'blur' }
                ],
            },
            address: '',

        };
    },
    created() { },
    methods: {
        change() {
            this.$forceUpdate(); //强制刷新
        },
        getConnectsList() {
            //在前端分页代码
            console.log(this.connectInfos_demo);
            let begin = (this.queryInfo.pagenum - 1) * this.queryInfo.pagesize;
            let end = this.queryInfo.pagenum * this.queryInfo.pagesize;
            this.connectInfos = this.connectInfos_demo.slice(begin, end);
            this.queryInfo.pagecount = this.connectInfos_demo.length;
            //   console.log(this.connectInfos_demo.length, this.queryInfo.pagesize, this.queryInfo.pagecount,Math.ceil(this.queryInfo.pagecount));
        },
        queryConnectsList(obj) {
            this.getConnectsList();
        },
        handleEdit(index, row) {
            console.log(
                "操作第" + index + "个目录:",
                "\n数据为connectInfos" + this.connectInfos[index].userId
            );
            this.editConnectForm = this.connectInfos[index];
            this.showEditDialog();
            this.editDisable = false;
            this.dialogTitle = "修改接水点信息";
        },
        handleQuery(index, row) {
            console.log(
                "查看第" + index + "个目录:",
                "\n数据为connectInfos" + this.connectInfos[index].userId
            );
            this.editConnectForm = this.connectInfos[index];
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
            console.log('getlocation:', obj);
            this.locationInput = obj;//记录哪个框唤醒的，后续值输入到哪个框
        },
        editLocationDialogClosed() {
            this.showLocation = false;
            console.log(this.address);
            this[this.locationInput]();//动态选择需要把地图输入到哪个框内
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
        }
    },
};
</script>