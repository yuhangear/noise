<template>
    <el-container style="height: 100%;">

        <div id="app" style="height: 100%; margin: 10px; padding: 10px; background-color: #ffffff;">

            <el-header height="80px" id="h2">
                <span style="line-height: 40px; font-size: 24px;">用户信息  </span>
                <el-button style="float: right; margin-top:8px" type="primary" @click="handleCreate">
                    添加用户
                </el-button>
            </el-header>

            <el-card shadow="always" style="margin-bottom: 20px;">
                <template slot="header">
                    <span>用户列表</span>
                </template>
                <el-table :data="tableData">
                    <el-table-column prop="id" label="ID" width="180"></el-table-column>
                    <el-table-column prop="name" label="姓名" width="180"></el-table-column>
                    <el-table-column prop="role" label="角色" width="180"></el-table-column>
                    <el-table-column prop="community" label="小区" width="180"></el-table-column>
                    <el-table-column prop="privilegeLevel" label="权限等级" width="180"></el-table-column>
                    <el-table-column label="操作" width="150">
                        <template slot-scope="scope">
                            <el-button type="text" size="small" @click="handleEdit(scope.row)">编辑</el-button>
                            <el-button type="text" size="small" @click="handleDelete(scope.row)">删除</el-button>
                        </template>
                    </el-table-column>
                </el-table>
            </el-card>
            <el-dialog :title="pumpForm.action === 'create'? '添加泵房' : '编辑泵房'" :visible.sync="pumpDialogVisible">
                <el-form :model="pumpForm" ref="pumpFormRef">
                    <el-form-item label="小区名称" prop="community_name">
                        <el-input v-model="pumpForm.community_name"></el-input>
                    </el-form-item>
                    <el-form-item label="位置" prop="location">
                        <el-input v-model="pumpForm.location"></el-input>
                    </el-form-item>
                    <el-form-item label="纬度" prop="latitude">
                        <el-input v-model="pumpForm.latitude"></el-input>
                    </el-form-item>
                    <el-form-item label="经度" prop="longitude">
                        <el-input v-model="pumpForm.longitude"></el-input>
                    </el-form-item>
                    <el-form-item label="隔音罩数量" prop="soundproof_cover_count">
                        <el-input v-model="pumpForm.soundproof_cover_count"></el-input>
                    </el-form-item>
                    <el-form-item label="供水类型" prop="water_supply_type">
                        <el-input v-model="pumpForm.water_supply_type"></el-input>
                    </el-form-item>
                    <el-form-item label="泵机组数量" prop="pump_unit_count">
                        <el-input v-model="pumpForm.pump_unit_count"></el-input>
                    </el-form-item>
                    <el-form-item label="泵额定功率" prop="pump_rated_power">
                        <el-input v-model="pumpForm.pump_rated_power"></el-input>
                    </el-form-item>
                    <el-form-item label="总设备数量" prop="total_devices">
                        <el-input v-model="pumpForm.total_devices"></el-input>
                    </el-form-item>
                    <el-form-item label="在线设备数量" prop="online_devices">
                        <el-input v-model="pumpForm.online_devices"></el-input>
                    </el-form-item>
                </el-form>
                <span slot="footer">
                    <el-button @click="pumpDialogVisible = false">取消</el-button>
                    <el-button type="primary" @click="handleSavePumpRoom">确定</el-button>
                </span>
            </el-dialog>

            <el-divider></el-divider>
            <el-header height="80px" id="h2">
                <span style="line-height: 40px; font-size: 24px;">泵房信息  </span>
                <el-button style="float: right; margin-top:8px" type="primary" @click="handleCreatePumpRoom">
                    添加泵房
                </el-button>
            </el-header>
            <el-card shadow="always">
                <template slot="header">
                    <span>泵房列表</span>
                </template>
                <el-table :data="pumpTableData">
                    <el-table-column prop="pump_id" label="ID" width="180"></el-table-column>
                    <el-table-column prop="community_name" label="小区名称" width="180"></el-table-column>
                    <el-table-column prop="location" label="位置" width="180"></el-table-column>
                    <el-table-column prop="latitude" label="纬度" width="180"></el-table-column>
                    <el-table-column prop="longitude" label="经度" width="180"></el-table-column>
                    <el-table-column prop="soundproof_cover_count" label="隔音罩数量" width="180"></el-table-column>
                    <el-table-column prop="water_supply_type" label="供水类型" width="180"></el-table-column>
                    <el-table-column prop="pump_unit_count" label="泵机组数量" width="180"></el-table-column>
                    <el-table-column prop="pump_rated_power" label="泵额定功率" width="180"></el-table-column>
                    <el-table-column prop="total_devices" label="总设备数量" width="180"></el-table-column>
                    <el-table-column prop="online_devices" label="在线设备数量" width="180"></el-table-column>
                    <el-table-column label="操作" width="150">
                        <template slot-scope="scope">
                            <el-button type="text" size="small" @click="handleEditPump(scope.row)">编辑</el-button>
                            <el-button type="text" size="small" @click="handleDeletePump(scope.row)">删除</el-button>
                        </template>
                    </el-table-column>
                </el-table>
            </el-card>

            <el-dialog title="添加用户" :visible.sync="dialogVisible">
                <el-form :model="userForm" :rules="rules" ref="userFormRef">
                    <el-form-item label="姓名" prop="name">
                        <el-input v-model="userForm.name"></el-input>
                    </el-form-item>
                    <el-form-item label="角色" prop="role">
                        <el-select v-model="userForm.role">
                            <el-option label="系统管理员" value="管理员"></el-option>
                            <el-option label="普通用户" value="用户"></el-option>
                        </el-select>
                    </el-form-item>
                    <el-form-item label="小区" prop="community">
                        <el-input v-model="userForm.community"></el-input>
                    </el-form-item>
                    <el-form-item label="密码" prop="password">
                        <el-input v-model="userForm.password" type="password"></el-input>
                    </el-form-item>
                    <el-form-item label="权限等级" prop="privilegeLevel">
                        <el-input v-model="userForm.privilegeLevel"></el-input>
                    </el-form-item>
                </el-form>
                <span slot="footer">
                    <el-button @click="dialogVisible = false">取消</el-button>
                    <el-button type="primary" @click="handleCreateUser">确定</el-button>
                </span>
            </el-dialog>
        </div>
    </el-container>
</template>

<script>
import axios from "axios";
import { baseUrl } from '@/api/url';
axios.defaults.baseURL = baseUrl;

export default {
    data() {
        return {
            dialogVisible: false,
            userForm: {
                name: '',
                role: '',
                community: '',
                password: '',
                privilegeLevel: '',
            },
            rules: {
                name: [
                    { required: true, message: '请输入姓名', trigger: 'blur' },
                ],
                password: [
                    { required: true, message: '请输入密码', trigger: 'blur' },
                ],
                role: [
                    { required: true, message: '请选择角色', trigger: 'change' },
                ],
                community: [
                    { required: true, message: '请输入小区', trigger: 'blur' },
                ],
                privilegeLevel: [
                    { required: true, message: '请选择权限等级', trigger: 'change' },
                ],
            },
            tableData: [],

            pumpDialogVisible: false,
            pumpForm: {
                action: 'create',
                community_name: '',
                location: '',
                latitude: '',
                longitude: '',
                soundproof_cover_count: '',
                water_supply_type: '',
                pump_unit_count: '',
                pump_rated_power: '',
                total_devices: '',
                online_devices: '',
            },
            pumpTableData: [],
        };
    },
    methods: {
        handleEdit(row) {
            // 编辑操作
        },
        handleDelete(row) {
            const token = localStorage.getItem('userToken');
            const data = {
                operation: 'delete',
                user_id: row.id
            };
            axios.post('/api/users', data, {
                headers: {
                    token: token
                }
            })
          .then((res) => {
                if (res.data.code === 0) {
                    this.$message.success('删除用户成功');
                    this.getUserData();
                } else {
                    this.$message.error(res.data.message);
                }
            })
          .catch((err) => {
                console.error(err);
                this.$message.error('删除用户失败，请检查网络连接');
            });
        },
        handleCreate() {
            this.dialogVisible = true;
        },
        handleCreateUser() {
            this.$refs.userFormRef.validate((valid) => {
                const token = localStorage.getItem('userToken');
                if (valid) {
                    // 发送添加用户请求
                    this.dialogVisible = false;
                    const data = {
                        operation: 'create',
                        username: this.userForm.name,
                        password: this.userForm.password,
                        role: this.userForm.role,
                        community: this.userForm.community,
                        privilegeLevel: this.userForm.privilegeLevel
                    };
                    axios.post('/api/users', data, {
                        headers: {
                            token: token
                        }
                    })
                  .then((res) => {
                        if (res.data.code === 0) {
                            this.tableData.push({
                                id: res.data.data.userId,
                                name: this.userForm.name,
                                role: this.userForm.role,
                                community: this.userForm.community,
                                privilegeLevel: this.userForm.privilegeLevel
                            });
                            this.userForm = {
                                name: '',
                                password: '',
                                role: '',
                                community: '',
                                privilegeLevel: ''
                            };
                            this.$message.success('添加用户成功');
                            this.getUserData();
                        } else {
                            this.$message.error(res.data.message);
                        }
                    })
                  .catch((err) => {
                        console.error(err);
                        this.$message.error('添加用户失败，请检查网络连接');
                    });
                } else {
                    this.$message.error('请检查输入信息');
                }
            });
        },
        getUserData() {
            const token = localStorage.getItem('userToken');
            const data = {
                operation: 'get_all'
            };
            axios.post('/api/users', data, {
                headers: {
                    token: token
                }
            })
          .then((res) => {
                if (res.data.code === 0) {
                    const users = res.data.data;
                    const mappedUsers = users.map((user) => {
                        return {
                            id: user.user_id,
                            name: user.username,
                            role: user.role,
                            community: user.community,
                            privilegeLevel: user.privilegeLevel
                        };
                    });
                    this.tableData = mappedUsers;

                    console.log(this.tableData)
                } else {
                    this.$message.error(res.data.message);
                }
            })
          .catch((err) => {
                console.error(err);
                this.$message.error('获取用户数据失败，请检查网络连接');
            });
        },

        getPumpData() {
            const data = {
                action: 'get_all'
            };
            axios.post('/api/pump_rooms/', data)
               .then((res) => {
                    if (res.data.code === 0) {
                        this.pumpTableData = res.data.data;
                    } else {
                        this.$message.error(res.data.message);
                    }
                })
               .catch((err) => {
                    console.error(err);
                    this.$message.error('获取泵房数据失败，请检查网络连接');
                });
        },
        handleCreatePumpRoom() {
            this.pumpForm.action = 'create';
            this.pumpForm = {
                action: 'create',
                community_name: '',
                location: '',
                latitude: '',
                longitude: '',
                soundproof_cover_count: '',
                water_supply_type: '',
                pump_unit_count: '',
                pump_rated_power: '',
                total_devices: '',
                online_devices: '',
            };
            this.pumpDialogVisible = true;
        },
        handleSavePumpRoom() {
            // 复制 pumpForm 数据，避免直接修改原始对象
            const dataToSend = {...this.pumpForm };

            axios.post('/api/pump_rooms/', dataToSend)
             .then((res) => {
                    if (res.data.code === 0) {
                        this.$message.success(this.pumpForm.action === 'create'? '添加泵房成功' : '编辑泵房成功');
                        this.pumpDialogVisible = false;
                        this.getPumpData();
                    } else {
                        this.$message.error(res.data.message);
                    }
                })
             .catch((err) => {
                    console.error(err);
                    this.$message.error('操作泵房信息失败，请检查网络连接');
                });
        },
        handleEditPump(row) {
            this.pumpForm = {...row, action: 'update' };
            this.pumpDialogVisible = true;
        },
        handleDeletePump(row) {
            const data = {
                action: 'delete',
                pump_id: row.pump_id
            };
            axios.post('/api/pump_rooms/', data)
               .then((res) => {
                    if (res.data.code === 0) {
                        this.$message.success('删除泵房成功');
                        this.getPumpData();
                    } else {
                        this.$message.error(res.data.message);
                    }
                })
               .catch((err) => {
                    console.error(err);
                    this.$message.error('删除泵房失败，请检查网络连接');
                });
        }
    },
    created() {
        this.getUserData();
        this.getPumpData();
    },
};
</script>

<style>
.el-card {
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}
.el-table {
    margin: 0;
}
.el-header {
    background-color: #ffffff;
    margin: 0;
    padding: 20px;
    box-sizing: border-box;
    flex-shrink: 0;
    text-align: left;
    justify-content: center;
}
#h2 {
    background-color: #ffffff;
    margin: 0;
    padding: 20px;
    box-sizing: border-box;
    flex-shrink: 0;
    text-align: left;
    justify-content: center;
}
.el-table th {
  background-color: #f3f3f3!important;
}
.el-input--small {
    font-size: 14px;
}
</style>