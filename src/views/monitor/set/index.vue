<template>
    <div class="settings-container">
        <el-container class="settings-layout">
            <!-- 用户信息部分 -->
            <div class="settings-section">
                <el-header class="section-header">
                    <div class="header-content">
                        <div class="header-title">
                            <i class="el-icon-user"></i>
                            <span>用户信息</span>
                        </div>
                        <el-button type="primary" icon="el-icon-plus" @click="handleCreate">
                            添加用户
                        </el-button>
                    </div>
                </el-header>

                <el-card class="section-card" shadow="hover">
                    <template slot="header">
                        <div class="card-header">
                            <span>用户列表</span>
                            <el-tag v-if="tableData.length > 0" type="info" size="small">
                                共 {{ tableData.length }} 个用户
                            </el-tag>
                        </div>
                    </template>
                    <el-table 
                        :data="tableData" 
                        class="settings-table"
                        border
                        stripe
                        v-loading="userLoading"
                        element-loading-text="加载中...">
                        <el-table-column prop="id" label="ID" width="120" align="center"></el-table-column>
                        <el-table-column prop="name" label="姓名" width="150" align="center"></el-table-column>
                        <el-table-column prop="role" label="角色" width="150" align="center">
                            <template slot-scope="scope">
                                <el-tag :type="scope.row.role === '管理员' ? 'danger' : 'primary'" size="small">
                                    {{ scope.row.role }}
                                </el-tag>
                            </template>
                        </el-table-column>
                        <el-table-column prop="community" label="小区" width="180" align="center"></el-table-column>
                        <el-table-column prop="privilegeLevel" label="权限等级" width="150" align="center">
                            <template slot-scope="scope">
                                <el-rate 
                                    v-model="scope.row.privilegeLevel" 
                                    disabled 
                                    show-score
                                    text-color="#ff9900"
                                    score-template="{value}">
                                </el-rate>
                            </template>
                        </el-table-column>
                        <el-table-column label="操作" width="200" align="center" fixed="right">
                            <template slot-scope="scope">
                                <el-button type="primary" size="small" icon="el-icon-edit" @click="handleEdit(scope.row)">编辑</el-button>
                                <el-button type="danger" size="small" icon="el-icon-delete" @click="handleDelete(scope.row)">删除</el-button>
                            </template>
                        </el-table-column>
                    </el-table>
                    <el-empty 
                        v-if="!userLoading && tableData.length === 0" 
                        description="暂无用户数据"
                        :image-size="120"
                        style="padding: 40px 0;">
                    </el-empty>
                </el-card>
            </div>
            <!-- 泵房对话框 -->
            <el-dialog 
                :title="pumpForm.action === 'create' ? '添加泵房' : '编辑泵房'" 
                :visible.sync="pumpDialogVisible"
                width="600px"
                :close-on-click-modal="false">
                <el-form 
                    :model="pumpForm" 
                    ref="pumpFormRef" 
                    :rules="pumpRules"
                    label-width="120px">
                    <el-row :gutter="20">
                        <el-col :span="12">
                            <el-form-item label="小区名称" prop="community_name">
                                <el-input v-model="pumpForm.community_name" placeholder="请输入小区名称"></el-input>
                            </el-form-item>
                        </el-col>
                        <el-col :span="12">
                            <el-form-item label="位置" prop="location">
                                <el-input v-model="pumpForm.location" placeholder="请输入位置"></el-input>
                            </el-form-item>
                        </el-col>
                    </el-row>
                    <el-row :gutter="20">
                        <el-col :span="12">
                            <el-form-item label="纬度" prop="latitude">
                                <el-input v-model="pumpForm.latitude" placeholder="请输入纬度"></el-input>
                            </el-form-item>
                        </el-col>
                        <el-col :span="12">
                            <el-form-item label="经度" prop="longitude">
                                <el-input v-model="pumpForm.longitude" placeholder="请输入经度"></el-input>
                            </el-form-item>
                        </el-col>
                    </el-row>
                    <el-row :gutter="20">
                        <el-col :span="12">
                            <el-form-item label="隔音罩数量" prop="soundproof_cover_count">
                                <el-input-number v-model="pumpForm.soundproof_cover_count" :min="0" style="width: 100%;"></el-input-number>
                            </el-form-item>
                        </el-col>
                        <el-col :span="12">
                            <el-form-item label="供水类型" prop="water_supply_type">
                                <el-input v-model="pumpForm.water_supply_type" placeholder="请输入供水类型"></el-input>
                            </el-form-item>
                        </el-col>
                    </el-row>
                    <el-row :gutter="20">
                        <el-col :span="12">
                            <el-form-item label="泵机组数量" prop="pump_unit_count">
                                <el-input-number v-model="pumpForm.pump_unit_count" :min="0" style="width: 100%;"></el-input-number>
                            </el-form-item>
                        </el-col>
                        <el-col :span="12">
                            <el-form-item label="泵额定功率" prop="pump_rated_power">
                                <el-input-number v-model="pumpForm.pump_rated_power" :min="0" :precision="2" style="width: 100%;"></el-input-number>
                            </el-form-item>
                        </el-col>
                    </el-row>
                    <el-row :gutter="20">
                        <el-col :span="12">
                            <el-form-item label="总设备数量" prop="total_devices">
                                <el-input-number v-model="pumpForm.total_devices" :min="0" style="width: 100%;"></el-input-number>
                            </el-form-item>
                        </el-col>
                        <el-col :span="12">
                            <el-form-item label="在线设备数量" prop="online_devices">
                                <el-input-number v-model="pumpForm.online_devices" :min="0" style="width: 100%;"></el-input-number>
                            </el-form-item>
                        </el-col>
                    </el-row>
                </el-form>
                <span slot="footer" class="dialog-footer">
                    <el-button @click="pumpDialogVisible = false">取消</el-button>
                    <el-button type="primary" @click="handleSavePumpRoom">确定</el-button>
                </span>
            </el-dialog>

            <!-- 泵房信息部分 -->
            <div class="settings-section">
                <el-header class="section-header">
                    <div class="header-content">
                        <div class="header-title">
                            <i class="el-icon-office-building"></i>
                            <span>泵房信息</span>
                        </div>
                        <el-button type="primary" icon="el-icon-plus" @click="handleCreatePumpRoom">
                            添加泵房
                        </el-button>
                    </div>
                </el-header>
                <el-card class="section-card" shadow="hover">
                    <template slot="header">
                        <div class="card-header">
                            <span>泵房列表</span>
                            <el-tag v-if="pumpTableData.length > 0" type="info" size="small">
                                共 {{ pumpTableData.length }} 个泵房
                            </el-tag>
                        </div>
                    </template>
                    <el-table 
                        :data="pumpTableData" 
                        class="settings-table"
                        border
                        stripe
                        v-loading="pumpLoading"
                        element-loading-text="加载中...">
                        <el-table-column prop="pump_id" label="ID" width="100" align="center"></el-table-column>
                        <el-table-column prop="community_name" label="小区名称" width="150" align="center" show-overflow-tooltip></el-table-column>
                        <el-table-column prop="location" label="位置" width="150" align="center" show-overflow-tooltip></el-table-column>
                        <el-table-column prop="latitude" label="纬度" width="120" align="center"></el-table-column>
                        <el-table-column prop="longitude" label="经度" width="120" align="center"></el-table-column>
                        <el-table-column prop="soundproof_cover_count" label="隔音罩数量" width="130" align="center"></el-table-column>
                        <el-table-column prop="water_supply_type" label="供水类型" width="130" align="center"></el-table-column>
                        <el-table-column prop="pump_unit_count" label="泵机组数量" width="130" align="center"></el-table-column>
                        <el-table-column prop="pump_rated_power" label="泵额定功率(KW)" width="140" align="center"></el-table-column>
                        <el-table-column prop="total_devices" label="总设备数" width="120" align="center"></el-table-column>
                        <el-table-column prop="online_devices" label="在线设备数" width="130" align="center">
                            <template slot-scope="scope">
                                <el-tag :type="scope.row.online_devices === scope.row.total_devices ? 'success' : 'warning'" size="small">
                                    {{ scope.row.online_devices }}/{{ scope.row.total_devices }}
                                </el-tag>
                            </template>
                        </el-table-column>
                        <el-table-column label="操作" width="200" align="center" fixed="right">
                            <template slot-scope="scope">
                                <el-button type="primary" size="small" icon="el-icon-edit" @click="handleEditPump(scope.row)">编辑</el-button>
                                <el-button type="danger" size="small" icon="el-icon-delete" @click="handleDeletePump(scope.row)">删除</el-button>
                            </template>
                        </el-table-column>
                    </el-table>
                    <el-empty 
                        v-if="!pumpLoading && pumpTableData.length === 0" 
                        description="暂无泵房数据"
                        :image-size="120"
                        style="padding: 40px 0;">
                    </el-empty>
                </el-card>
            </div>

            <!-- 用户对话框 -->
            <el-dialog 
                title="添加用户" 
                :visible.sync="dialogVisible"
                width="500px"
                :close-on-click-modal="false">
                <el-form 
                    :model="userForm" 
                    :rules="rules" 
                    ref="userFormRef"
                    label-width="100px">
                    <el-form-item label="姓名" prop="name">
                        <el-input v-model="userForm.name" placeholder="请输入姓名"></el-input>
                    </el-form-item>
                    <el-form-item label="角色" prop="role">
                        <el-select v-model="userForm.role" placeholder="请选择角色" style="width: 100%;">
                            <el-option label="系统管理员" value="管理员"></el-option>
                            <el-option label="普通用户" value="用户"></el-option>
                        </el-select>
                    </el-form-item>
                    <el-form-item label="小区" prop="community">
                        <el-input v-model="userForm.community" placeholder="请输入小区"></el-input>
                    </el-form-item>
                    <el-form-item label="密码" prop="password">
                        <el-input v-model="userForm.password" type="password" placeholder="请输入密码" show-password></el-input>
                    </el-form-item>
                    <el-form-item label="权限等级" prop="privilegeLevel">
                        <el-rate v-model="userForm.privilegeLevel" :max="5" show-text></el-rate>
                    </el-form-item>
                </el-form>
                <span slot="footer" class="dialog-footer">
                    <el-button @click="dialogVisible = false">取消</el-button>
                    <el-button type="primary" @click="handleCreateUser">确定</el-button>
                </span>
            </el-dialog>
        </el-container>
    </div>
</template>

<script>
import axios from "axios";
import { baseUrl } from '@/api/url';
axios.defaults.baseURL = baseUrl;

export default {
    data() {
        return {
            userLoading: false,
            pumpLoading: false,
            dialogVisible: false,
            userForm: {
                name: '',
                role: '',
                community: '',
                password: '',
                privilegeLevel: 1,
            },
            rules: {
                name: [
                    { required: true, message: '请输入姓名', trigger: 'blur' },
                ],
                password: [
                    { required: true, message: '请输入密码', trigger: 'blur' },
                    { min: 6, message: '密码长度至少6位', trigger: 'blur' },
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
                soundproof_cover_count: 0,
                water_supply_type: '',
                pump_unit_count: 0,
                pump_rated_power: 0,
                total_devices: 0,
                online_devices: 0,
            },
            pumpRules: {
                community_name: [
                    { required: true, message: '请输入小区名称', trigger: 'blur' },
                ],
                location: [
                    { required: true, message: '请输入位置', trigger: 'blur' },
                ],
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
            this.userLoading = true;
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
                this.userLoading = false;
                if (res.data.code === 0) {
                    const users = res.data.data || [];
                    const mappedUsers = users.map((user) => {
                        return {
                            id: user.user_id,
                            name: user.username,
                            role: user.role,
                            community: user.community,
                            privilegeLevel: user.privilegeLevel || 1
                        };
                    });
                    this.tableData = mappedUsers;
                } else {
                    this.$message.error(res.data.message || '获取用户数据失败');
                }
            })
          .catch((err) => {
                this.userLoading = false;
                console.error(err);
                this.$message.error('获取用户数据失败，请检查网络连接');
            });
        },

        getPumpData() {
            this.pumpLoading = true;
            const data = {
                action: 'get_all'
            };
            axios.post('/api/pump_rooms/', data)
               .then((res) => {
                    this.pumpLoading = false;
                    if (res.data.code === 0) {
                        this.pumpTableData = res.data.data || [];
                    } else {
                        this.$message.error(res.data.message || '获取泵房数据失败');
                    }
                })
               .catch((err) => {
                    this.pumpLoading = false;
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

<style scoped>
@import "../common_css/variables.css";
@import "../common_css/common.css";

.settings-container {
    width: 100%;
    height: 100%;
    background-color: var(--bg-tertiary);
    padding: var(--spacing-lg);
    box-sizing: border-box;
    overflow-y: auto;
}

.settings-layout {
    height: 100%;
}

.settings-section {
    margin-bottom: var(--spacing-xl);
}

.settings-section:last-child {
    margin-bottom: 0;
}

.section-header {
    height: auto !important;
    padding: 0;
    margin-bottom: var(--spacing-md);
}

.header-content {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: var(--spacing-md);
    background-color: var(--bg-primary);
    border-radius: var(--border-radius-large);
    box-shadow: var(--box-shadow-light);
}

.header-title {
    display: flex;
    align-items: center;
    gap: var(--spacing-sm);
    font-size: var(--font-size-h2);
    font-weight: 600;
    color: var(--text-primary);
}

.header-title i {
    color: var(--primary-color);
    font-size: var(--font-size-extra-large);
}

.section-card {
    border-radius: var(--border-radius-large);
}

.card-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: var(--font-size-h3);
    font-weight: 600;
    color: var(--text-primary);
}

.settings-table {
    width: 100%;
}

.settings-table :deep(.el-table__header) {
    background-color: var(--bg-secondary);
}

.settings-table :deep(.el-table th) {
    background-color: var(--bg-secondary) !important;
    color: var(--text-primary);
    font-weight: 600;
    font-size: var(--font-size-base);
}

.settings-table :deep(.el-table td) {
    color: var(--text-regular);
    font-size: var(--font-size-base);
}

.settings-table :deep(.el-table--striped .el-table__body tr.el-table__row--striped td) {
    background-color: #fafafa;
}

.settings-table :deep(.el-table__row:hover) {
    background-color: #f5f7fa;
}

/* 对话框样式 */
.el-dialog {
    border-radius: var(--border-radius-large);
}

.el-dialog__header {
    background: linear-gradient(135deg, var(--primary-color) 0%, var(--primary-light) 100%);
    border-bottom: none;
    padding: var(--spacing-lg);
    border-radius: var(--border-radius-large) var(--border-radius-large) 0 0;
}

.el-dialog__title {
    font-size: var(--font-size-h3);
    font-weight: 600;
    color: #ffffff;
}

.el-dialog__headerbtn .el-dialog__close {
    color: #ffffff;
    font-size: var(--font-size-large);
}

.el-dialog__body {
    padding: var(--spacing-lg);
}

.el-dialog__footer {
    border-top: 1px solid var(--border-lighter);
    padding: var(--spacing-lg);
    background-color: var(--bg-secondary);
}

.el-form-item__label {
    font-weight: 500;
    color: var(--text-primary);
}
</style>