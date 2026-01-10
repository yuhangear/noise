<template>
  <div class="app-container" style="height: 100%">
    <!-- 使用 el-card 包裹头部筛选区域 -->
    <el-card class="filter-card" shadow="always">
      <template #header>
        <div class="card-header">筛选条件</div>
      </template>
      <div style="display: flex; justify-content: space-between; align-items: center;">
        <div></div>
        <div>
          <el-select v-model="listQuery.pump_id" placeholder="小区" clearable style="width: 130px" class="filter-item">
            <el-option v-for="(value, key) in villageDict" :key="key" :label="value" :value="key" />
          </el-select>
          <el-select v-model="listQuery.device_type" placeholder="设备类型" clearable class="filter-item" style="width: 130px">
            <el-option v-for="item in deviceType" :key="item" :label="item" :value="item" />
          </el-select>
          <el-button v-waves class="filter-item" style="margin-left: 10px;" type="primary" icon="el-icon-search" @click="handleFilter">
            查找
          </el-button>
          <el-button class="filter-item" style="margin-left: 10px;" type="primary" icon="el-icon-edit" @click="handleCreate">
            添加
          </el-button>
        </div>
      </div>
    </el-card>

    <!-- 使用 el-card 包裹表格区域 -->
    <el-card class="table-card" shadow="always">
      <template #header>
        <div class="card-header">设备列表</div>
      </template>
      <el-table
        :key="tableKey"
        v-loading="listLoading"
        :data="list"
        border
        fit
        highlight-current-row
        style="width: 100%;"
        @sort-change="sortChange"
        :header-row-style="{ backgroundColor: '#eef5ff' }"
        :row-class-name="tableRowClassName"
      >
        <el-table-column label="设备编号" prop="device_id" sortable="custom" align="center" width="160" :class-name="getSortClass('device_id')">
          <template slot-scope="{row}">
            <span>{{ row.device_id }}</span>
          </template>
        </el-table-column>

        <el-table-column label="设备名称" width="110px" align="center">
          <template slot-scope="{row}">
            <span>{{ row.device_name }}</span>
          </template>
        </el-table-column>
        <el-table-column label="设备类型" width="110px" align="center">
          <template slot-scope="{row}">
            <span>{{ row.device_type }}</span>
          </template>
        </el-table-column>
        <el-table-column label="设备阈值" width="80px" align="center">
          <template slot-scope="{row}">
            <span>{{ row.device_threshold }}</span>
          </template>
        </el-table-column>
        <el-table-column label="设备位置" align="center" width="95">
          <template slot-scope="{row}">
            <span>{{ villageDict[row.pump_id] }}</span>
          </template>
        </el-table-column>
        <el-table-column label="数据流地址" class-name="status-col" align="center" width="100">
          <template slot-scope="{row}">
            <span>{{ row.data_stream_url }}</span>
          </template>
        </el-table-column>
        <el-table-column label="发送类型" class-name="status-col" align="center" width="100">
          <template slot-scope="{row}">
            <span>{{ row.send_type }}</span>
          </template>
        </el-table-column>
        <el-table-column label="操作" align="center" width="120">
          <template slot-scope="{row}">
            <el-button type="text" size="mini" @click="readDate(row)">读取</el-button>
            <el-button type="text" size="mini" @click="handleEdit(row)">修改</el-button>
            <el-button type="text" size="mini" @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <!-- 使用 el-card 包裹分页区域 -->
    <el-card class="pagination-card" shadow="always">
      <pagination style=" text-align: right ; padding:0 40px 0 10px " v-show="total>0" :total="total" :page.sync="listQuery.page" :limit.sync="listQuery.limit" @pagination="getList" />
    </el-card>

    <el-dialog :title="textMap[dialogStatus]" :visible.sync="dialogFormVisible">
      <el-form ref="dataForm" :rules="rules" :model="temp" label-position="left"  style="width: 400px; margin-left:50px;">
        <el-form-item label="设备编号" prop="device_id">
          <el-input v-model="temp.device_id" disabled :disabled="dialogStatus === 'update'" ></el-input>
        </el-form-item>
        <el-form-item label="设备名称" prop="device_name">
          <el-input v-model="temp.device_name"></el-input>
        </el-form-item>

        <el-form-item label="设备类型" prop="device_type" >
          <el-select v-model="temp.device_type" placeholder="请选择设备类型" style="display: block;" >
            <el-option v-for="item in deviceType" :key="item" :label="item" :value="item" />
          </el-select>
        </el-form-item>

        <el-form-item label="设备阈值" prop="device_threshold">
          <el-input v-model="temp.device_threshold"></el-input>
        </el-form-item>
        <el-form-item label="设备位置" prop="pump_id">
          <el-select v-model="temp.pump_id" placeholder="请选择小区" style="display: block;" >
            <el-option v-for="(value, key) in villageDict" :key="key" :label="value" :value="key" />
          </el-select>
        </el-form-item>
        <el-form-item label="终端ID" prop="data_stream_url">
          <el-input v-model="temp.data_stream_url"></el-input>
        </el-form-item>
        <el-form-item label="发送类型" prop="send_type">
          <el-input v-model="temp.send_type"></el-input>
        </el-form-item>
      </el-form>
      <div slot="footer" class="dialog-footer">
        <el-button @click="dialogFormVisible = false">
          取消
        </el-button>
        <el-button type="primary" @click="dialogStatus==='create'?createData():updateData()">
          确认
        </el-button>
      </div>
    </el-dialog>
  </div>
</template>

<script>
import axios from "axios";
import { baseUrl } from '@/api/url';
import waves from '@/directive/waves'; // waves directive
import { parseTime } from '@/utils';
import Pagination from '@/components/Pagination'; // secondary package based on el-pagination

axios.defaults.baseURL = baseUrl;

export default {
  name: 'ComplexTable',
  components: { Pagination },
  directives: { waves },
  filters: {
    statusFilter(status) {
      const statusMap = {
        published: 'success',
        draft: 'info',
        deleted: 'danger'
      };
      return statusMap[status];
    },
    typeFilter(type) {
      const calendarTypeOptions = [
        { key: 'CN', display_name: 'China' },
        { key: 'US', display_name: 'USA' },
        { key: 'JP', display_name: 'Japan' },
        { key: 'EU', display_name: 'Eurozone' }
      ];
      const calendarTypeKeyValue = calendarTypeOptions.reduce((acc, cur) => {
        acc[cur.key] = cur.display_name;
        return acc;
      }, {});
      return calendarTypeKeyValue[type];
    }
  },
  data() {
    return {
      tableKey: 0,
      list: null,
      total: 0,
      listLoading: true,
      listQuery: {
        page: 1,
        limit: 20,
        pump_id: undefined,
        device_type: undefined,
        action: 'query'
      },
      deviceType: ["麦克风阵列", "声级器", "振动传感器"],
      sortOptions: [{ label: 'ID Ascending', key: '+device_id' }, { label: 'ID Descending', key: '-device_id' }],
      statusOptions: ['published', 'draft', 'deleted'],
      showReviewer: false,
      temp: {
        device_id: "",
        device_name: "",
        device_threshold: '',
        device_type: "",
        pump_id: '',
        data_stream_url: '',
        send_type: ''
      },
      dialogFormVisible: false,
      dialogStatus: '',
      textMap: {
        update: '修改',
        create: '添加'
      },
      dialogPvVisible: false,
      pvData: [],
      rules: {
        device_name: [{ required: true, message: '设备名称是必填项', trigger: 'blur' }],
        device_type: [{ required: true, message: '设备类型是必填项', trigger: 'change' }],
        device_threshold: [{ required: true, message: '设备阈值是必填项', trigger: 'blur' }],
        pump_id: [{ required: true, message: '设备位置是必填项', trigger: 'change' }],
        data_stream_url: [{ required: true, message: '终端ID是必填项', trigger: 'blur' }],
        send_type: [{ required: true, message: '发送类型是必填项', trigger: 'blur' }]
      },
      downloadLoading: false,
      villageDict: {
      }
    };
  },
  created() {
    this.getList();
    this.getPumpData();
    console.log(this.villageDict)
  },
  methods: {
    getPumpData() {
      const data = {
        action: 'get_all'
      };
      axios.post('/api/pump_rooms/', data)
     .then((res) => {
        if (res.data.code === 0) {
          console.log(res.data.data)
          res.data.data.forEach(pump => {
            this.villageDict[pump.pump_id] = pump.community_name; // 假设pump_location是泵房位置字段
          });
        } else {
          this.$message.error(res.data.message);
        }
      })
     .catch((err) => {
        console.error(err);
        this.$message.error('获取泵房数据失败，请检查网络连接');
      });
    },

    getList() {
      this.listLoading = true;
      const token = localStorage.getItem('userToken');
      axios.post('/api/devices/', {
        ...this.listQuery
      }, {
        headers: {
          'token': token
        }
      })
      .then(response => {
        this.list = response.data.data;
        this.total = this.list.length;
        this.listLoading = false;
      })
      .catch(error => {
        console.error(error);
        this.listLoading = false;
      });
    },
    handleFilter() {
      this.listQuery.page = 1;
      this.getList();
    },
    sortChange(data) {
      const { prop, order } = data;
      if (prop === 'device_id') {
        this.sortByID(order);
      }
    },
    sortByID(order) {
      if (order === 'ascending') {
        this.listQuery.sort = '+device_id';
      } else {
        this.listQuery.sort = '-device_id';
      }
      this.handleFilter();
    },
    resetTemp() {
      this.temp = {
        device_id: "",
        device_name: "",
        device_threshold: '',
        device_type: "",
        pump_id: '',
        data_stream_url: '',
        send_type: ''
      };
    },
    handleCreate() {
      this.resetTemp();
      this.dialogStatus = 'create';
      this.dialogFormVisible = true;
      this.$nextTick(() => {
        this.$refs['dataForm'].clearValidate();
      });
    },
    createData() {
      this.$refs['dataForm'].validate(valid => {
        if (valid) {
          const token = localStorage.getItem('userToken');
          const data = {
            action: 'add',
            ...this.temp
          };
          axios.post('/api/devices/', data, {
            headers: {
              'token': token
            }
          })
          .then(res => {
            if (res.data.code === 0) {
              this.dialogFormVisible = false;
              this.$message.success('添加成功！');
              this.getList();
            } else {
              this.$message.error('添加失败！');
            }
          })
          .catch(err => {
            this.$message.error('添加失败！');
          });
        }
      });
    },
    handleEdit(row) {
      this.temp = { ...row };
      this.dialogStatus = 'update';
      this.dialogFormVisible = true;
      this.$nextTick(() => {
        this.$refs['dataForm'].clearValidate();
      });
    },

    updateData() {
      this.$refs['dataForm'].validate(valid => {
        if (valid) {
          const token = localStorage.getItem('userToken');
          const data = {
            action: 'update',
            ...this.temp
          };
          axios.post('/api/devices/', data, {
            headers: {
              'token': token
            }
          })
          .then(res => {
            if (res.data.code === 0) {
              this.dialogFormVisible = false;
              this.$message.success('修改成功！');
              this.getList();
            } else {
              this.$message.error('修改失败！');
            }
          })
          .catch(err => {
            this.$message.error('修改失败！');
          });
        }
      });
    },
    handleDelete(row) {
      const token = localStorage.getItem('userToken');
      const data = {
        action: 'delete',
        device_id: row.device_id
      };
      axios.post('/api/devices/', data, {
        headers: {
          'token': token
        }
      })
      .then(res => {
        if (res.data.code === 0) {
          this.$message.success('删除成功！');
          this.getList();
        } else {
          this.$message.error('删除失败！');
        }
      })
      .catch(error => {
        this.$message.error('删除失败！');
      });
    },

    readDate(row) {
        const token = localStorage.getItem('userToken');
        const data = {
            action: 'read',
            data_stream_url: row.data_stream_url ,
            device_id : row.device_id
        };
        axios.post('/api/devices/', data, {
            headers: {
                'token': token
            }
        })
        .then(res => {
            if (res.data.code === 0) {
                this.$message.success('Started reading data!');
            } else {
                this.$message.error('Failed to start reading data!');
            }
        })
        .catch(error => {
            this.$message.error('Failed to start reading data!');
        });
    },

    handleFetchPv(pv) {
      // 此处未修改原逻辑，若有需要可根据实际情况调整
      // fetchPv(pv).then(response => {
      //   this.pvData = response.data.pvData;
      //   this.dialogPvVisible = true;
      // });
    },
    formatJson(filterVal) {
      return this.list.map(v => filterVal.map(j => {
        if (j === 'timestamp') {
          return parseTime(v[j]);
        } else {
          return v[j];
        }
      }));
    },
    getSortClass: function(key) {
      const sort = this.listQuery.sort;
      return sort === `+${key}` ? 'ascending' : 'descending';
    }
  }
};
</script>

<style scoped>
/* 整体容器样式 */
.app-container {
  background-color: white;
  padding: 20px;
}

/* 卡片通用样式，用于筛选、表格和分页区域 */
.filter-card,
.table-card,
.pagination-card {
  margin-bottom: 20px;
  border: 1px solid #ebeef5;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
}

/* 卡片头部样式 */
.card-header {
  font-size: 18px;
  font-weight: bold;
  color: #333;
}

/* 筛选区域输入框和按钮样式 */
.filter-item {
  margin-right: 10px;
}

/* 表格样式 */
.el-table {
  font-size: 14px;
  border: 1px solid #ccc;
}

.el-table th {
  font-weight: bold;
  color: #333;
  background-color: #eef5ff;
}

/* 表格行悬停样式 */
.hover-row:hover {
  background-color: #f5f5f5;
}

/* 分页区域样式 */
.pagination-card {
  padding: 10px;
}

/* 对话框样式 */
.el-dialog {
  border-radius: 4px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
}

.el-dialog__header {
  background-color: #eef5ff;
  border-bottom: 1px solid #ebeef5;
}

.el-dialog__title {
  font-size: 18px;
  font-weight: bold;
  color: #333;
}

.el-dialog__footer {
  border-top: 1px solid #ebeef5;
  padding: 15px;
  text-align: right;
}

/* 表单样式 */
.el-form-item {
  margin-bottom: 20px;
}

.el-form-item__label {
  font-weight: bold;
}

/* 按钮样式 */
/* .el-button {
  border-radius: 4px;
}

.el-button--primary {
  background-color: #409eff;
  border-color: #409eff;
}

.el-button--primary:hover {
  background-color: #66b1ff;
  border-color: #66b1ff;
}

.el-button--text {
  color: #409eff;
}

.el-button--text:hover {
  color: #66b1ff;
} */
</style>