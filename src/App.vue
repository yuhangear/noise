<template>
  <div id="app" style="color:#606266">
    <router-view></router-view>
  </div>
</template>
<script>
export default {
  name: "App",

};

</script>


<style>
@import "./assets/css/main.css"; /*  导入样式 */

@font-face {
  font-family: "puhui";
  src: url("./assets/fonts/AlibabaPuHuiTi-2-55-Regular.ttf");
}
@font-face {
  font-family: "titi";
  src: url("./assets/fonts/PangMenZhengDaoBiaoTiTi-1.ttf");
}
.el-table {
  width: 100%;
}
.el-table__header-wrapper table,
.el-table__body-wrapper table {
  width: 100% !important;
}
.el-table__body,
.el-table__footer,
.el-table__header {
  table-layout: auto;
}
.el-tab-pane {
  width: 100%;
  height: 100%;
}
.el-tabs__content {
  height: calc(100% - 40px);
  box-sizing: border-box;
}

</style>
