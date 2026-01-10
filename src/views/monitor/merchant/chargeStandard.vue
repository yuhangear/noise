<template slot-scope="scope">
  <div class="merchant_view_box">
    <!-- 页首导航 -->
    <el-breadcrumb separator-class="el-icon-arrow-right">
      <el-breadcrumb-item :to="{ path: '/monitor' }">首页</el-breadcrumb-item>
      <el-breadcrumb-item>客户管理</el-breadcrumb-item>
      <el-breadcrumb-item>水费标准</el-breadcrumb-item>
    </el-breadcrumb>
    <!-- 卡片视图 -->
    <div class="merchant-card">
      <el-card>
        <el-form :mode="this.igradients" label-width="80px">
          <el-row :gutter="12">
            <el-col>
              <el-descriptions class="margin-top" title="居民用水" :column="3" direction="vertical" border>
                <template slot="extra">
                  <el-tooltip placement="top">
                    <div slot="content">{{ this.iTips }}</div>
                    <el-button icon="el-icon-check" type="primary" size="small">保存</el-button>
                  </el-tooltip>
                  <el-button  icon="el-icon-download" type="primary" size="small">下载</el-button>
                </template>
                <el-descriptions-item v-for="gradient in igradients" span="1">
                  <template slot="label">
                    <i class="el-icon-add"></i>
                    {{ gradient.label }}
                  </template>
                  <el-form-item label="金额" style="white-space: nowrap">
                    <el-input placeholder="请输入金额" v-model="gradient.value"><template
                        slot="append">元/吨</template></el-input>
                  </el-form-item>
                  <el-form-item label="范围" style="white-space: nowrap; width: 200px">
                    <el-input placeholder="请输入金额" v-model="gradient.minSize"><template
                        slot="append">吨</template></el-input>
                    ---
                    <el-input placeholder="请输入金额" v-model="gradient.maxSize"><template
                        slot="append">吨</template></el-input>
                  </el-form-item>
                </el-descriptions-item>

                <el-descriptions-item span="1">
                  <template slot="label">
                    <span @click="showAddIGradientDialog()">
                      <i class="el-icon-circle-plus-outline"></i>
                      添加梯度
                    </span>
                    <span @click="showDeleteIGradientDialog()">
                      <i class="el-icon-remove-outline"></i>
                      删除梯度
                    </span>
                  </template>
                </el-descriptions-item>
              </el-descriptions>
            </el-col>
          </el-row>
        </el-form>
      </el-card>

      <el-card>
        <el-form :mode="this.mgradients" label-width="80px">
          <el-row :gutter="12">
            <el-col>
              <el-descriptions class="margin-top" title="商业用水" :column="3" direction="vertical" border>
                <template slot="extra">
                  <el-tooltip placement="top">
                    <div slot="content">{{ this.eTips }}</div>
                    <el-button icon="el-icon-check" type="primary" size="small">保存</el-button>
                  </el-tooltip>
                  <el-button  icon="el-icon-download" type="primary" size="small">下载</el-button>
                </template>
                <el-descriptions-item v-for="gradient in mgradients" span="1">
                  <template slot="label">
                    <i class="el-icon-add"></i>
                    {{ gradient.label }}
                  </template>
                  <el-form-item label="金额" style="white-space: nowrap">
                    <el-input placeholder="请输入金额" v-model="gradient.value"><template
                        slot="append">元/吨</template></el-input>
                  </el-form-item>
                  <el-form-item label="范围" style="white-space: nowrap; width: 200px">
                    <el-input placeholder="请输入金额" v-model="gradient.minSize"><template
                        slot="append">吨</template></el-input>
                    ---
                    <el-input placeholder="请输入金额" v-model="gradient.maxSize"><template
                        slot="append">吨</template></el-input>
                  </el-form-item>
                </el-descriptions-item>

                <el-descriptions-item span="1">
                  <template slot="label">
                    <span @click="showAddMGradientDialog()">
                      <i class="el-icon-circle-plus-outline"></i>
                      添加梯度
                    </span>
                    <span @click="showDeleteMGradientDialog()">
                      <i class="el-icon-remove-outline"></i>
                      删除梯度
                    </span>
                  </template>
                </el-descriptions-item>
              </el-descriptions>
            </el-col>
          </el-row>
        </el-form>
      </el-card>


      <el-card>
        <el-form :mode="this.sgradients" label-width="80px">
          <el-row :gutter="12">
            <el-col>
              <el-descriptions class="margin-top" title="特种用水" :column="3" direction="vertical" border>
                <template slot="extra">
                  <el-tooltip placement="top">
                    <div slot="content">{{ this.eTips }}</div>
                    <el-button icon="el-icon-check" type="primary" size="small">保存</el-button>
                  </el-tooltip>
                  <el-button  icon="el-icon-download" type="primary" size="small">下载</el-button>
                </template>
                <el-descriptions-item v-for="gradient in sgradients" span="1">
                  <template slot="label">
                    <i class="el-icon-add"></i>
                    {{ gradient.label }}
                  </template>
                  <el-form-item label="金额" style="white-space: nowrap">
                    <el-input placeholder="请输入金额" v-model="gradient.value"><template
                        slot="append">元/吨</template></el-input>
                  </el-form-item>
                  <el-form-item label="范围" style="white-space: nowrap; width: 200px">
                    <el-input placeholder="请输入金额" v-model="gradient.minSize"><template
                        slot="append">吨</template></el-input>
                    ---
                    <el-input placeholder="请输入金额" v-model="gradient.maxSize"><template
                        slot="append">吨</template></el-input>
                  </el-form-item>
                </el-descriptions-item>

                <el-descriptions-item span="1">
                  <template slot="label">
                    <span @click="showAddSGradientDialog()">
                      <i class="el-icon-circle-plus-outline"></i>
                      添加梯度
                    </span>
                    <span @click="showDeleteSGradientDialog()">
                      <i class="el-icon-remove-outline"></i>
                      删除梯度
                    </span>
                  </template>
                </el-descriptions-item>
              </el-descriptions>
            </el-col>
          </el-row>
        </el-form>
      </el-card>

    </div>
    <el-dialog :title="addIGradientTitle" :visible.sync="addIGradientVisible" width="30%" :before-close="handleClose">
      <el-form ref="formInhabitant" :model="formInhabitant" label-width="80px">
        <el-form-item label="梯度名称">
          <el-input placeholder="输入第几梯度" v-model="formInhabitant.label"></el-input>
        </el-form-item>
        <el-form-item label="梯度代号">
          <el-input placeholder="01 02 ····" v-model="formInhabitant.name"></el-input>
        </el-form-item>
        <el-form-item label="收费标准">
          <el-input placeholder="第一梯度为2.88吨" v-model="formInhabitant.value"></el-input>
        </el-form-item>
        <el-form-item label="取值范围">
          <el-col :span="8">
            <el-form-item prop="date1">
              <el-input readonly="true" v-model="igradients.slice(-1)[0].maxSize"></el-input>
            </el-form-item>
          </el-col>
          <el-col class="line" :span="1">-</el-col>
          <el-col :span="8">
            <el-form-item prop="date2">
              <el-input placeholder="-1代表无限" v-model="formInhabitant.maxSize"></el-input>
            </el-form-item>
          </el-col>
          <el-col :span="1"></el-col>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="addIGradient()">立即创建</el-button>
          <el-button @click="addIGradientVisible = false">取消</el-button>
        </el-form-item>
      </el-form>
    </el-dialog>
    <el-dialog title="提示" :visible.sync="dialogVisible" width="30%">
      <span>是否确认删除梯度信息</span>
      <span slot="footer" class="dialog-footer">
        <el-button @click="dialogVisible = false">取 消</el-button>
        <el-button type="primary" @click="deleteIGradient()">确 定</el-button>
      </span>
    </el-dialog>

    <el-dialog :title="addMGradientTitle" :visible.sync="addMGradientVisible" width="30%" :before-close="handleClose">
      <el-form ref="formMerchant" :model="formMerchant" label-width="80px">
        <el-form-item label="梯度名称">
          <el-input placeholder="输入第几梯度" v-model="formMerchant.label"></el-input>
        </el-form-item>
        <el-form-item label="梯度代号">
          <el-input placeholder="01 02 ····" v-model="formMerchant.name"></el-input>
        </el-form-item>
        <el-form-item label="收费标准">
          <el-input placeholder="第一梯度为2.88吨" v-model="formMerchant.value"></el-input>
        </el-form-item>
        <el-form-item label="取值范围">
          <el-col :span="8">
            <el-form-item prop="date1">
              <el-input readonly="true" v-model="mgradients.slice(-1)[0].maxSize"></el-input>
            </el-form-item>
          </el-col>
          <el-col class="line" :span="1">-</el-col>
          <el-col :span="8">
            <el-form-item prop="date2">
              <el-input placeholder="-1代表无限" v-model="formMerchant.maxSize"></el-input>
            </el-form-item>
          </el-col>
          <el-col :span="1"></el-col>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="addMGradient()">立即创建</el-button>
          <el-button @click="addMGradientVisible = false">取消</el-button>
        </el-form-item>
      </el-form>
    </el-dialog>
    <el-dialog title="提示" :visible.sync="dialogVisible2" width="30%">
      <span>是否确认删除梯度信息</span>
      <span slot="footer" class="dialog-footer">
        <el-button @click="dialogVisible2 = false">取 消</el-button>
        <el-button type="primary" @click="deleteMGradient()">确 定</el-button>
      </span>
    </el-dialog>


    <el-dialog :title="addSGradientTitle" :visible.sync="addSGradientVisible" width="30%">
      <el-form ref="formSpecial" :model="formSpecial" label-width="80px">
        <el-form-item label="梯度名称">
          <el-input placeholder="输入第几梯度" v-model="formSpecial.label"></el-input>
        </el-form-item>
        <el-form-item label="梯度代号">
          <el-input placeholder="01 02 ····" v-model="formSpecial.name"></el-input>
        </el-form-item>
        <el-form-item label="收费标准">
          <el-input placeholder="第一梯度为2.88吨" v-model="formSpecial.value"></el-input>
        </el-form-item>
        <el-form-item label="取值范围">
          <el-col :span="8">
            <el-form-item prop="date1">
              <el-input readonly="true" v-model="sgradients.slice(-1)[0].maxSize"></el-input>
            </el-form-item>
          </el-col>
          <el-col class="line" :span="1">-</el-col>
          <el-col :span="8">
            <el-form-item prop="date2">
              <el-input placeholder="-1代表无限" v-model="formSpecial.maxSize"></el-input>
            </el-form-item>
          </el-col>
          <el-col :span="1"></el-col>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="addSGradient()">立即创建</el-button>
          <el-button @click="addSGradientVisible = false">取消</el-button>
        </el-form-item>
      </el-form>
    </el-dialog>
    <el-dialog title="提示" :visible.sync="dialogVisible3" width="30%">
      <span>是否确认删除梯度信息</span>
      <span slot="footer" class="dialog-footer">
        <el-button @click="dialogVisible3 = false">取 消</el-button>
        <el-button type="primary" @click="deleteSGradient()">确 定</el-button>
      </span>
    </el-dialog>
  </div>
</template>

<script>
export default {
  data() {
    return {
      iTips: '居民生活用水实行阶梯价格制度。居民生活用水阶梯水价设置应当不少于三级，级差按不低于1:1.5:3的比例安排。其中，第一阶梯水价原则上应当按照补偿成本的水平确定，并应当考虑本期生产能力利用情况。',
      eTips: '非居民用水及特种用水实行超定额累进加价制度，原则上水量分档不少于三档，二档水价加价标准不低于0.5倍，三档水价加价标准不低于1倍，具体分档水量和加价标准由各地自行确定。缺水地区要根据实际情况加大加价标准，充分反映水资源稀缺程度。',

      dialogVisible: false,
      dialogVisible2: false,
      dialogVisible3: false,
      addIGradientVisible: false,
      addMGradientVisible: false,
      addSGradientVisible: false,
      addIGradientTitle: "",
      addMGradientTitle: "",
      addSGradientTitle: "",
      igradients: [
        {
          name: "01",
          label: "第一梯度",
          value: 2.88,
          minSize: 0,
          maxSize: 15,
        },
        {
          name: "02",
          label: "第二梯度",
          value: 3.64,
          minSize: 15,
          maxSize: 22,
        },
        {
          name: "03",
          label: "第三梯度",
          value: 4.39,
          minSize: 22,
          maxSize: -1,
        },
      ],
      mgradients: [
        {
          name: "01",
          label: "第一梯度",
          value: 4.88,
          minSize: 0,
          maxSize: 15,
        },
        {
          name: "02",
          label: "第二梯度",
          value: 7.64,
          minSize: 15,
          maxSize: 22,
        },
        {
          name: "03",
          label: "第三梯度",
          value: 10.39,
          minSize: 22,
          maxSize: -1,
        },
      ],
      sgradients: [
        {
          name: "01",
          label: "第一梯度",
          value: 4.88,
          minSize: 0,
          maxSize: 15,
        },
        {
          name: "02",
          label: "第二梯度",
          value: 7.64,
          minSize: 15,
          maxSize: 22,
        },
        {
          name: "03",
          label: "第三梯度",
          value: 10.39,
          minSize: 22,
          maxSize: -1,
        },
      ],
      formInhabitant: {
        name: "",
        label: "",
        value: "",
        minSize: "",
        maxSize: "",
      },
      formMerchant: {
        name: "",
        label: "",
        value: "",
        minSize: "",
        maxSize: "",
      },
      formSpecial: {
        name: "",
        label: "",
        value: "",
        minSize: "",
        maxSize: "",
      },
    };
  },
  created() { },
  methods: {
    showAddIGradientDialog() {
      this.addIGradientVisible = !this.addIGradientVisible;
      this.addIGradientTitle = "添加梯度信息";
    },
    addIGradient() {
      this.addIGradientVisible = !this.addIGradientVisible;
      this.igradients.push(this.formInhabitant);
    },
    showDeleteIGradientDialog() {
      this.dialogVisible = !this.dialogVisible;
    },
    deleteIGradient() {
      this.dialogVisible = false;
      this.igradients.pop();
    },
    //商业
    showAddMGradientDialog() {
      
      this.addMGradientTitle = "添加梯度信息";
      this.addMGradientVisible = !this.addMGradientVisible;
    },
    addMGradient() {
      this.addMGradientVisible = !this.addMGradientVisible;
      this.mgradients.push(this.formMerchant);
    },
    showDeleteMGradientDialog() {
      this.dialogVisible2 = !this.dialogVisible2;
    },
    deleteMGradient() {
      this.dialogVisible2 = false;
      this.mgradients.pop();
    },
    //特种
    showAddSGradientDialog() {
      this.addSGradientVisible = !this.addSGradientVisible;
      this.addSGradientTitle = "添加梯度信息";
    },
    addSGradient() {
      console.log(this.addSGradientTitle);
      this.addSGradientVisible = !this.addSGradientVisible;
      this.sgradients.push(this.formSpecial);
    },
    showDeleteSGradientDialog() {
      this.dialogVisible3 = !this.dialogVisible3;
    },
    deleteSGradient() {
      this.dialogVisible3 = false;
      this.sgradients.pop();
    },


  },
};
</script>

<style scoped></style>
