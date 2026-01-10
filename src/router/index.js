import Vue from "vue";
import Router from "vue-router";
Vue.use(Router);
const router = new Router({
  mode: "history", //vue-router默认是hash模式，在hash模式下，是会有#号在URL上，在路由的第一行添加 mode:history来去掉#号
  routes: [{
    path: "/",
    redirect: "/login",
  },
  // {
  //   path: "/monitor",
  //   redirect: "/monitor/overview",
  // },
  {
    path: "/test",
    component: (resolve) => require(["../views//monitor/system_layout/Header.vue"], resolve),
  },
  //主頁APP.vue進來后用頁面替換router-view組件。通過children實現導航欄的內部替換
  //系统权限路由
  {
    path: "/monitor",
    component: (resolve) =>
      require(["../views/monitor/system_layout/Home.vue"], resolve),
    meta: {
      title: "自述文件",
    },
    children: [

          {
            path: "/monitor/live",
            components: {
              one_my: () => import('../views/monitor/live'),
            },
          },
          {
            path: "/monitor/history",
            components: {
              one_my: () => import('../views/monitor/history'),
            },
          },
          {
            path: "/monitor/alert",
            components: {
              one_my: () => import('../views/monitor/alert'),
            },
          },
          {
            path: "/monitor/device",
            components: {
              one_my: () => import('../views/monitor/device'),
            },
          },
          {
            path: "/monitor/set",
            components: {
              one_my: () => import('../views/monitor/set'),
            },
          },
          {
            path: "/monitor/icustomers",
            components: {
              one_my: () => import('../views/monitor/merchant/ecustomers.vue'),
            },
          },
          {
            path: "/test",
            components: {
              merchant_router: () => import('../views/monitor/merchant/test.vue'),
            }
          },

        


      {
        path: "/monitor/overview",
        component: (resolve) =>
          require(["../views/monitor/overview/index.vue"], resolve),
        meta: {
          title: "综合总览",
        },
      },

    ],
  },
  {
    path: "/login",
    component: (resolve) => require(["../views/login/index.vue"], resolve),
  },





  ],
});


export default router;