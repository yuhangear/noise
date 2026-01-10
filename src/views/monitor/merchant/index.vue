<template>
  <!-- 营销总体 -->
  <div class="merchant_view_box">
    <el-container class="content_container">
      <el-aside :width="isCollapse ? '64px' : '300px'">
        <!--<el-scrollbar>-->
        <!--default-active選中高亮-->

        <el-menu
          background-color="#545c64"
          text-color="#fff"
          active-text-color="#ffd04b"
          :default-active="activePath"
          :unique-opened="true"
          router
          :collapse="isCollapse"
          collapse-transition="true"
          ><div class="toggle-button" @click="toggleCollapse()">|||</div>
          <NavMenu :navMenus="menuData"></NavMenu>
          <!--把菜單欄數據命名navMenus并傳給NavMenu.vue,collapse为导航栏缩放-->
        </el-menu>
        <!--</el-scrollbar>-->
      </el-aside>

      <el-main>
        <transition name="move" mode="out-in"
          ><!--過度動畫-->
          <keep-alive :include="tagsList"
            ><!--保證在遇到錯誤頁面后切回可以到原頁面-->
            <router-view name="merchant_router"></router-view
            ><!--vue路由設置，如果配置了路由將替換該區域-->
          </keep-alive>
        </transition>
      </el-main>
    </el-container>
  </div>
</template>

<script>
import NavMenu from "./NavMenu.vue";
import axios from 'axios';
export default {
  components: {
    NavMenu: NavMenu,
  },
  data() {
    return {
      isCollapse: false,
      activePath: "",
      menuData:[],
      menuData_demo: [
        {
          //一级
          entity: {
            id: 0,
            name: "customerManagerment",
            icon: "el-icon-message",
            alias: "客户管理",
          },
          childs: [
            {
              entity: {
                id: 1,
                icon: "el-icon-message",
                alias: "个人",
                name: "/monitor/merchant/icustomers",
              },
            },
            {
              entity: {
                id: 3,
                icon: "el-icon-star-off",
                alias: "接水点管理",
                name: "/monitor/merchant/wposition",
              },
            },
            {
              entity: {
                id: 2,
                icon: "el-icon-message",
                alias: "企业",
                name: "/monitor/merchant/ecustomers",
              },
            },
          ],
        },
        {
          //一级
          entity: {
            id: 1,
            name: "systemManage",
            icon: "el-icon-message",
            alias: "抄表管理",
          },
          //二级
          childs: [
            {
              entity: {
                id: 10,
                icon: "el-icon-message",
                alias: "水表查询",
              },
              childs: [
                {
                  entity: {
                    id: 11,
                    icon: "el-icon-message",
                    alias: "抄表记录",
                    name: "/monitor/merchant/wmetersearch",
                  },
                },
                {
                  entity: {
                    id: 12,
                    name: "roleManage",
                    icon: "el-icon-bell",
                    alias: "水表查询",
                    value: "/system/role",
                  },
                },
              ],
            },
            {
              entity: {
                id: 4,
                name: "roleManage",
                icon: "el-icon-bell",
                alias: "抄表人维护",
                value: "/system/role",
              },
            },
          ],
        },
        {
          //一级
          entity: {
            id: 6,
            name: "userManage",
            icon: "el-icon-news",
            alias: "收费管理",
          },
          //二级
          childs: [
            {
              entity: {
                id: 7,
                name: "/monitor/merchant/watersearch",
                icon: "el-icon-phone-outline",
                alias: "水费查询",
              },
              //三级
              childs: [
                {
                  entity: {
                    id: 11,
                    icon: "el-icon-message",
                    alias: "应收水费查询",
                    name: "/monitor/merchant/swatersearch",
                  },
                },
                {
                  entity: {
                    id: 12,
                    name: "/monitor/merchant/awatersearch",
                    icon: "el-icon-bell",
                    alias: "实收水费查询",
                  },
                },
                {
                  entity: {
                    id: 13,
                    name: "/monitor/merchant/invoicemanage",
                    icon: "el-icon-bell",
                    alias: "开票查询",
                  },
                },
              ],
            },
            {
              entity: {
                id: 14,
                name: "/monitor/merchant/chargestandard",
                icon: "el-icon-sold-out",
                alias: "收费标准",
              },
            },
            {
              entity: {
                id: 15,
                name: "payManager",
                icon: "el-icon-sold-out",
                alias: "缴费管理",
              },
              childs: [
                {
                  entity: {
                    id: 16,
                    name: "bankWh",
                    icon: "el-icon-sold-out",
                    alias: "银行代扣",
                  },
                  childs: [
                    {
                      entity: {
                        id: 17,
                        icon: "el-icon-sold-out",
                        alias: "签约记录查询",
                        name: "/monitor/merchant/whsignsearch",
                      },
                    },
                    {
                      entity: {
                        id: 18,
                        icon: "el-icon-sold-out",
                        alias: "缴费记录查询",
                        name: "/monitor/merchant/whpaysearch",
                      },
                    },
                    {
                      entity: {
                        id: 19,
                        icon: "el-icon-sold-out",
                        alias: "对账查询",
                        name: "/monitor/merchant/whrecsearch",
                      },
                    },
                  ],
                },
                {
                  entity: {
                    id: 20,
                    name: "bankSp",
                    icon: "el-icon-sold-out",
                    alias: "银行自缴",
                  },
                  childs: [
                    {
                      entity: {
                        id: 21,
                        icon: "el-icon-sold-out",
                        alias: "签约记录查询",
                        name: "/monitor/merchant/bspsignsearch",
                      },
                    },
                    {
                      entity: {
                        id: 22,
                        icon: "el-icon-sold-out",
                        alias: "缴费记录查询",
                        name: "/monitor/merchant/bsppaysearch",
                      },
                    },
                    {
                      entity: {
                        id: 23,
                        icon: "el-icon-sold-out",
                        alias: "对账查询",
                        name: "/monitor/merchant/bsprecsearch",
                      },
                    },
                  ],
                },
                {
                  entity: {
                    id: 24,
                    name: "thirdPay",
                    icon: "el-icon-sold-out",
                    alias: "第三方平台代扣",
                  },
                  childs: [
                    {
                      entity: {
                        id: 25,
                        icon: "el-icon-sold-out",
                        alias: "签约记录查询",
                        name: "/monitor/merchant/tp/tpsignsearch",
                      },
                    },
                    {
                      entity: {
                        id: 26,
                        icon: "el-icon-sold-out",
                        alias: "缴费记录查询",
                        name: "/monitor/merchant/tp/tppaysearch",
                      },
                    },
                    {
                      entity: {
                        id: 27,
                        icon: "el-icon-sold-out",
                        alias: "对账查询",
                        name: "/monitor/merchant/tp/tprecsearch",
                      },
                    },
                  ],
                },
                {
                  entity: {
                    id: 28,
                    name: "thirdOwnPay",
                    icon: "el-icon-sold-out",
                    alias: "第三方平台自缴",
                  },
                  childs: [
                    {
                      entity: {
                        id: 29,
                        icon: "el-icon-sold-out",
                        alias: "签约记录查询",
                        name: "/monitor/merchant/to/tosignsearch",
                      },
                    },
                    {
                      entity: {
                        id: 30,
                        icon: "el-icon-sold-out",
                        alias: "缴费记录查询",
                        name: "/monitor/merchant/to/topaysearch",
                      },
                    },
                    {
                      entity: {
                        id: 31,
                        icon: "el-icon-sold-out",
                        alias: "对账查询",
                        name: "/monitor/merchant/to/torecsearch",
                      },
                    },
                  ],
                },
                {
                  entity: {
                    id: 32,
                    name: "waterPay",
                    icon: "el-icon-sold-out",
                    alias: "水务自缴",
                  },
                  childs: [
                    {
                      entity: {
                        id: 33,
                        icon: "el-icon-sold-out",
                        alias: "缴费记录查询",
                        name: "/monitor/merchant/nw/nwpaysearch",
                      },
                    },
                    {
                      entity: {
                        id: 34,
                        icon: "el-icon-sold-out",
                        alias: "对账查询",
                        name: "/monitor/merchant/nw/nwrecsearch",
                      },
                    },
                  ],
                },
              ],
            },
            {
              entity: {
                id: 211,
                name: "oweManager",
                icon: "el-icon-sold-out",
                alias: "欠费管理",
              },
              childs: [
                {
                  entity: {
                    id: 212,
                    icon: "el-icon-sold-out",
                    alias: "欠费查询",
                    name: "/monitor/merchant/owesearch",
                  },
                },
                {
                  entity: {
                    id: 213,
                    icon: "el-icon-sold-out",
                    alias: "欠费预警",
                    name: "/monitor/merchant/alertmanage",
                  },
                },
              ],
            },
          ],
        },
        {
          //一级
          entity: {
            id: 40,

            name: "contentManage",
            icon: "el-icon-rank",
            alias: "欠费管理",
          },
          //er级
          childs: [
            {
              entity: {
                id: 41,
                name: "classifyManage2",
                icon: "el-icon-printer",
                alias: "分类管理",
              },
              //三级
              childs: [
                {
                  entity: {
                    id: 42,
                    name: "classifyManage3",
                    icon: "el-icon-printer",
                    alias: "分类管理",
                  },
                  //四级
                  childs: [
                    {
                      entity: {
                        id: 43,
                        name: "classifyManage4",
                        icon: "el-icon-printer",
                        alias: "分类管理",
                        value: "/content/classify",
                      },
                    },
                  ],
                },
              ],
            },
          ],
          entity: {
            id: 44,

            name: "contentManage",
            icon: "el-icon-rank",
            alias: "特殊管理",
          },
        },
      ],
    };
  },

  created() {
    if(this.$isaxios){
      axios.post('/api/Menu/getMenu').then(
        res => {
          if (res.status == '200') {
            console.log("请求成功", res)
            this.menuData=res.data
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
      this.menuData=this.menuData_demo
    }


    this.activePath = window.sessionStorage.getItem("activePath");
  },
  methods: {
    toggleCollapse() {
      this.isCollapse = !this.isCollapse;
    },
  },
};
</script>

<style>
@import "../common_css/common.css";
</style>
