<template slot-scope="scope">
    <div class="merchant_view_box">
        <!-- 页首导航 -->
        <el-breadcrumb separator-class="el-icon-arrow-right">
            <el-breadcrumb-item :to="{ path: '/monitor' }">首页</el-breadcrumb-item>
            <el-breadcrumb-item>客户管理</el-breadcrumb-item>
            <el-breadcrumb-item>企业客户</el-breadcrumb-item>
        </el-breadcrumb>

        <!-- 卡片视图 -->
        <div class="merchant-card">
            <el-form :mode="this.queryInfo" label-width="80px">
                <el-row :gutter="20"><!-- gutter是指定每个分栏的间隔 -->
                    <el-col :span="7">
                        <el-form-item label="用户编号">
                            <el-input placeholder="请输入内容" v-model="queryInfo.query" clearable @clear="getUsersList()">
                            </el-input>
                        </el-form-item>
                    </el-col>
                    <el-col :span="7">
                        <el-form-item label="姓名">
                            <el-input placeholder="请输入内容" v-model="queryInfo.username">
                            </el-input>
                        </el-form-item>
                    </el-col>
                    <el-col :span="7">
                        <el-button type="primary" @click="queryUsersList(this)">查询</el-button>
                    </el-col>
                </el-row>
                <el-row :gutter="20"><!-- gutter是指定每个分栏的间隔 -->
                    <el-col :span="7">
                        <el-form-item label="登记地址"><!--查询标签-->
                            <!-- 分栏一共占24格，给搜索框7格，添加按钮4格 -->
                            <!-- 搜索与添加区域 -->
                            <el-input placeholder="请输入内容" v-model="queryInfo.address">
                            </el-input>
                        </el-form-item>
                    </el-col>
                    <el-col :span="7">
                        <el-form-item label="证件号"><!--查询标签-->
                            <!-- 分栏一共占24格，给搜索框7格，添加按钮4格 -->
                            <!-- 搜索与添加区域 -->
                            <el-input placeholder="请输入内容" v-model="queryInfo.idNo">
                            </el-input>
                        </el-form-item>
                    </el-col>
                </el-row>
            </el-form>
            <el-table :data="userInfos" style="width: 100%" border stripe>
                <el-table-column prop="userId" label="用户号"> </el-table-column>
                <el-table-column prop="username" label="姓名"> </el-table-column>
                <el-table-column prop="address" label="地址">
                </el-table-column>
                <el-table-column prop="status" label="状态"> </el-table-column>
                <el-table-column prop="updTime" label="更新时间"> </el-table-column>
                <el-table-column prop="oper" label="操作">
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
        <el-dialog :title="dialogTitle" :visible.sync="editDialogVisible" width="50%" @close="editDialogClosed"
            :close-on-click-model='false' style="text-align: center;align-items: center;">
            <el-form :model="editUserForm" :rules="editUserFormRules" ref="editUserFormRef" label-width="70px">
                <el-row :gutter="20" justify="center" type="flex" align="middle"><!-- gutter是指定每个分栏的间隔 -->
                    <el-col :span="10">
                        <el-form-item label="用户编号" prop="userId">
                            <el-input v-model="editUserForm.userId" :disabled="true"></el-input>
                        </el-form-item>
                    </el-col>
                    <el-col :span="10">
                        <el-form-item label="项目姓名" prop="projectName">
                            <el-input v-model="editUserForm.username" :disabled="editDisable"></el-input>
                        </el-form-item>
                    </el-col>
                </el-row>
                <el-row :gutter="20" justify="center" type="flex" align="middle"><!-- gutter是指定每个分栏的间隔 -->
                    <el-col :span="10">
                        <el-form-item label="申请单位" prop="address">
                            <el-input v-model="editUserForm.address" :disabled="editDisable"></el-input>
                        </el-form-item>
                    </el-col>
                    <el-col :span="10">
                        <el-form-item label="单位统一信用码" prop="addressNo">
                            <el-input v-model="editUserForm.addressNo" :disabled="editDisable"></el-input>
                        </el-form-item>
                    </el-col>
                </el-row>
                <el-row :gutter="20" justify="center" type="flex" align="middle"><!-- gutter是指定每个分栏的间隔 -->
                    <el-col :span="10">
                        <el-form-item label="是否在建单位" prop="address">
                            <el-input v-model="editUserForm.address" :disabled="editDisable"></el-input>
                        </el-form-item>
                    </el-col>
                    <el-col :span="10">
                        <el-form-item label="经办人" prop="addressNo">
                            <el-input v-model="editUserForm.addressNo" :disabled="editDisable"></el-input>
                        </el-form-item>
                    </el-col>
                </el-row>
                <el-row :gutter="20" justify="center" type="flex" align="middle"><!-- gutter是指定每个分栏的间隔 -->
                    <el-col :span="10">
                        <el-form-item label="详细地址" prop="address">
                            <el-input v-model="editUserForm.address" :disabled="editDisable"></el-input>
                        </el-form-item>
                    </el-col>
                    <el-col :span="10">
                        <el-form-item label="地区编号" prop="addressNo">
                            <el-input v-model="editUserForm.addressNo" :disabled="editDisable"></el-input>
                        </el-form-item>
                    </el-col>
                </el-row>
                <el-row :gutter="20" justify="center" type="flex" align="middle"><!-- gutter是指定每个分栏的间隔 -->
                    <el-col :span="10">
                        <el-form-item label="企业类型" prop="corpType">
                            <el-input v-model="editUserForm.idType" :disabled="editDisable"></el-input>
                        </el-form-item>
                    </el-col>
                    <el-col :span="10">
                        <el-form-item label="状态" prop="status">
                            <el-input v-model="editUserForm.idNo" :disabled="editDisable"></el-input>
                        </el-form-item>
                    </el-col>
                </el-row>
                <el-row :gutter="20" justify="center" type="flex" align="middle"><!-- gutter是指定每个分栏的间隔 -->
                    <el-col :span="10">
                        <el-form-item label="证件类型" prop="idType">
                            <el-input v-model="editUserForm.idType" :disabled="editDisable"></el-input>
                        </el-form-item>
                    </el-col>
                    <el-col :span="10">
                        <el-form-item label="证件号码" prop="idNo">
                            <el-input v-model="editUserForm.idNo" :disabled="editDisable"></el-input>
                        </el-form-item>
                    </el-col>
                </el-row>
                <el-row :gutter="20" justify="center" type="flex" align="middle"><!-- gutter是指定每个分栏的间隔 -->
                    <el-col :span="10">
                        <el-form-item label="用水类型" prop="usedType">
                            <el-input v-model="editUserForm.usedType" :disabled="editDisable"></el-input>
                        </el-form-item>
                    </el-col>
                    <el-col :span="10">
                        <el-form-item label="项目性质" prop="isResidence">
                            <el-input v-model="editUserForm.isResidence" :disabled="editDisable"></el-input>
                        </el-form-item>
                    </el-col>
                </el-row>
                <el-row :gutter="20" justify="center" type="flex" align="middle"><!-- gutter是指定每个分栏的间隔 -->
                    <el-col :span="10">
                        <el-form-item label="联系电话" prop="phone">
                            <el-input v-model="editUserForm.phone" :disabled="editDisable"></el-input>
                        </el-form-item>
                    </el-col>
                    <el-col :span="10">
                        <el-form-item label="联系电话2" prop="phone">
                            <el-input v-model="editUserForm.phone" :disabled="editDisable"></el-input>
                        </el-form-item>
                    </el-col>
                </el-row>
                <el-row :gutter="20" justify="center" type="flex" align="middle"
                    :disabled="editDisable"><!-- gutter是指定每个分栏的间隔 -->
                    <el-col :span="10">
                        <el-form-item label="注册时间" prop="registerTime">
                            <el-input v-model="editUserForm.registerTime" :disabled="editDisable"></el-input>
                        </el-form-item>
                    </el-col>
                    <el-col :span="10">
                        <el-form-item label="更新时间" prop="updTime">
                            <el-input v-model="editUserForm.updTime" :disabled="editDisable"></el-input>
                        </el-form-item>
                    </el-col>
                </el-row>
                <el-row :gutter="20" justify="center" type="flex" align="middle"><!-- gutter是指定每个分栏的间隔 -->
                    <el-col :span="10">
                        <el-form-item label="身份材料" prop="img1">
                            <el-input v-model="editUserForm.username" :disabled="editDisable"></el-input>
                        </el-form-item>
                    </el-col>
                    <el-col :span="10">
                        <el-form-item label="证明材料" prop="img2">
                            <el-input v-model="editUserForm.idNo" :disabled="editDisable"></el-input>
                        </el-form-item>
                    </el-col>
                </el-row>
                <el-row :gutter="20" justify="center" type="flex" align="middle"><!-- gutter是指定每个分栏的间隔 -->
                    <el-col :span="20">
                        <el-form-item label="备注" prop="remark">
                            <el-input type="text" v-model="editUserForm.remark" :disabled="editDisable"></el-input>
                        </el-form-item>
                    </el-col>
                </el-row>
            </el-form>
            <span slot="footer" class="dialog-footer">
                <el-button @click="editDialogVisible = false">取消</el-button>
                <el-button type="primary" @click="editDialogVisible = false">确定</el-button>
            </span>

        </el-dialog>
    </div>
</template>

<script>
export default {
    data() {

        var checkEmail = (rule, value, cb) => {
            // 验证邮箱的正则表达式
            const regEmail = /^([a-zA-Z0-9_-])+@([a-zA-Z0-9_-])+(\.[a-zA-Z0-9_-])+/;
            if (regEmail.test(value)) {
                // 合法的邮箱
                return cb();
            }
            cb(new Error("请输入合法的邮箱"));
        }

        //验证手机号的规则;
        var checkMobile = (rule, value, cb) => {
            // 验证手机号的正则表达式
            const regMobile = /^(0|86|17951)?(13[0-9]|15[012356789]|17[678]|18[0-9]|14[57])[0-9]{8}$/;
            if (regMobile.test(value)) {
                return cb();
            }
            cb(new Error("请输入合法的手机号"));
        };
        return {
            queryInfo: {
                query: "",
                username: "",
                address: "",
                idNo: "",
                pagenum: 1, //当前的页数
                pagesize: 10, //每页的数量
                pagecount: 1, //
            },
            editDisable: false,
            dialogTitle: '提示框',
            userInfos: [], //分页后数据
            userInfos_demo: [
                //假数据
                {
                    userId: "10001",
                    username: "zuosc",
                    address: "上海市普陀区金沙江路 1518 弄",
                    addressNo: "110004No1",
                    idType: "01",
                    idNo: "12345678910",
                    status: "有效",
                    usedType: "住宅用水",
                    isResidence: "是",
                    phone: "18186104388",
                    status: "有效",
                    remark: "",
                    registerTime: "2023-09-11 12:23:00",
                    updTime: "2023-09-11 12:23:00",
                },
                {
                    userId: "10002",
                    username: "zhuzhang",
                    address: "上海市普陀区金沙江路 1519 弄",
                    idNo: "12345678910",
                    status: "失效",
                    updTime: "2023-09-10 12:23:00",
                },
                {
                    userId: "10003",
                    username: "zuosc",
                    address: "上海市普陀区金沙江路 1518 弄",
                    idNo: "12345678910",
                    status: "有效",
                    updTime: "2023-09-11 12:23:00",
                },
                {
                    userId: "10004",
                    username: "zhuzhang",
                    address: "上海市普陀区金沙江路 1519 弄",
                    idNo: "12345678910",
                    status: "失效",
                    updTime: "2023-09-10 12:23:00",
                },
                {
                    userId: "10005",
                    username: "zuosc",
                    address: "上海市普陀区金沙江路 1518 弄",
                    idNo: "12345678910",
                    status: "有效",
                    updTime: "2023-09-11 12:23:00",
                },
                {
                    userId: "10006",
                    username: "zhuzhang",
                    address: "上海市普陀区金沙江路 1519 弄",
                    idNo: "12345678910",
                    status: "失效",
                    updTime: "2023-09-10 12:23:00",
                },
                {
                    userId: "10007",
                    username: "zuosc",
                    address: "上海市普陀区金沙江路 1518 弄",
                    idNo: "12345678910",
                    status: "有效",
                    updTime: "2023-09-11 12:23:00",
                },
                {
                    userId: "10008",
                    username: "zhuzhang",
                    address: "上海市普陀区金沙江路 1519 弄",
                    idNo: "12345678910",
                    status: "失效",
                    updTime: "2023-09-10 12:23:00",
                },
                {
                    userId: "10009",
                    username: "zuosc",
                    address: "上海市普陀区金沙江路 1518 弄",
                    idNo: "12345678910",
                    status: "有效",
                    updTime: "2023-09-11 12:23:00",
                },
                {
                    userId: "10010",
                    username: "zhuzhang",
                    address: "上海市普陀区金沙江路 1519 弄",
                    idNo: "12345678910",
                    status: "失效",
                    updTime: "2023-09-10 12:23:00",
                },
                {
                    userId: "10009",
                    username: "zuosc",
                    address: "上海市普陀区金沙江路 1518 弄",
                    idNo: "12345678910",
                    status: "有效",
                    updTime: "2023-09-11 12:23:00",
                },
                {
                    userId: "10010",
                    username: "zhuzhang",
                    address: "上海市普陀区金沙江路 1519 弄",
                    idNo: "12345678910",
                    status: "失效",
                    updTime: "2023-09-10 12:23:00",
                },
            ],
            editDialogVisible: false,
            editUserForm: {
            },
            editUserFormRules: {
                email: [{ requested: true, message: '请输入邮箱', trigger: 'blur' }, { validator: checkEmail, trigger: 'blur' }],
                mobile: [{ requested: true, message: '请输入手机号', trigger: 'blur' }, { validator: checkMobile, trigger: 'blur' }],

            },
        };
    },
    created() { },
    methods: {
        change() {
            this.$forceUpdate(); //强制刷新
        },
        getUsersList() {
            //在前端分页代码
            let begin = (this.queryInfo.pagenum - 1) * this.queryInfo.pagesize;
            let end = this.queryInfo.pagenum * this.queryInfo.pagesize;
            this.userInfos = this.userInfos_demo.slice(begin, end);
            this.queryInfo.pagecount = this.userInfos_demo.length;
            //   console.log(this.userInfos_demo.length, this.queryInfo.pagesize, this.queryInfo.pagecount,Math.ceil(this.queryInfo.pagecount));
        },
        queryUsersList(obj) {
            this.getUsersList();
        },
        handleEdit(index, row) {
            console.log("操作第" + index + "个目录:", "\n数据为userInfos" + this.userInfos[index].userId);
            this.editUserForm = this.userInfos[index];
            this.showEditDialog();
            this.editDisable = false;
            this.dialogTitle = '修改用户信息';
        },
        handleQuery(index, row) {
            console.log("查看第" + index + "个目录:", "\n数据为userInfos" + this.userInfos[index].userId);
            this.editUserForm = this.userInfos[index];
            this.showEditDialog();
            this.editDisable = true;
            this.dialogTitle = '查询用户信息'
        },
        handleDelete(index, row) {
            console.log("删除第" + index + "个目录");
        },

        handleSizeChange(newSize) {
            console.log(newSize);
            this.queryInfo.pagesize = newSize; //重新指定每页数据量
            this.getUsersList();
        },
        //监听 页码值 改变的事件
        handleCurrentChange(newPage) {
            console.log(newPage);
            this.queryInfo.pagenum = newPage; //重新指定当前页
            this.getUsersList();
        },
        editDialogClosed() {
            this.$refs.editUserFormRef.resetFields();
        },
        showEditDialog() {
            this.editDialogVisible = true;
        }
    },
};
</script>

<style scoped></style>
