<template>
  <span class="navMenu">
    <!-- 控制菜单效果 -->
    <template v-for="navMenu in navMenus">
      <!-- 最后一级菜单 -->
      <el-menu-item v-if="!navMenu.childs && navMenu.entity" :key="navMenu.entity.id" :data="navMenu"
        @click="saveNavState(navMenu.entity.name)"  :index="navMenu.entity.name+''">
        <i :class="navMenu.entity.icon"></i>
        <span slot="title">{{ navMenu.entity.alias }}</span>
      </el-menu-item>

      <!-- 此菜单下还有子菜单 -->
      <el-submenu v-if="navMenu.childs && navMenu.entity" :key="navMenu.entity.id" :data="navMenu"
        :index="navMenu.entity.name+''"> <!--index為跳轉地址，需要設置前綴-->
        <template slot="title">
          <i :class="navMenu.entity.icon"></i>
          <span > {{ navMenu.entity.alias }}</span>
        </template>
        <!-- 递归 -->
        <NavMenu :navMenus="navMenu.childs"></NavMenu>
      </el-submenu>
    </template>

  </span>
</template>

<script>
export default {
  name: 'NavMenu',
  props: ['navMenus'],
  data() {
    return {
      activePath: 'activePath',
    }
  },
  methods: {
    saveNavState(name) {
      window.sessionStorage.setItem('activePath', name);
      this.activePath = name;
    },
  }
}
</script>

<style></style>