// 统一 API
import req from '../utils/request'

// ---------- 认证 ----------
export const apiLogin = data => req.post('/api/auth/login', data)
export const apiRegister = data => req.post('/api/auth/register', data)
export const apiMe = () => req.get('/api/auth/me')

// ---------- 用户 ----------
export const apiUserPage = params => req.get('/api/user/page', { params })
export const apiUserSave = data => req.post('/api/user/save', data)
export const apiUserDelete = id => req.delete(`/api/user/${id}`)
export const apiProfileUpdate = data => req.put('/api/user/profile', data)
export const apiPasswordChange = data => req.put('/api/user/password', data)

// ---------- 角色 ----------
export const apiRolePage = params => req.get('/api/role/page', { params })
export const apiRoleAll = () => req.get('/api/role/all')
export const apiRoleSave = data => req.post('/api/role/save', data)
export const apiRoleDelete = id => req.delete(`/api/role/${id}`)
export const apiRoleMenus = id => req.get(`/api/role/menus/${id}`)
export const apiRoleAssign = data => req.post('/api/role/assign', data)

// ---------- 菜单 ----------
export const apiMenuList = () => req.get('/api/menu/list')
export const apiMenuAll = () => req.get('/api/menu/all')
export const apiMenuAssignable = () => req.get('/api/menu/assignable')
export const apiMenuMy = () => req.get('/api/menu/my')
export const apiMenuSave = data => req.post('/api/menu/save', data)
export const apiMenuDelete = id => req.delete(`/api/menu/${id}`)

// ---------- 分类 ----------
export const apiCategoryPage = params => req.get('/api/category/page', { params })
export const apiCategoryAll = () => req.get('/api/category/all')
export const apiCategorySave = data => req.post('/api/category/save', data)
export const apiCategoryDelete = id => req.delete(`/api/category/${id}`)

// ---------- 歌手 ----------
export const apiSingerPage = params => req.get('/api/singer/page', { params })
export const apiSingerAll = () => req.get('/api/singer/all')
export const apiSingerGet = id => req.get(`/api/singer/${id}`)
export const apiSingerSave = data => req.post('/api/singer/save', data)
export const apiSingerDelete = id => req.delete(`/api/singer/${id}`)

// ---------- 歌曲 ----------
export const apiSongPage = params => req.get('/api/song/page', { params })
export const apiSongHot = (limit = 10) => req.get('/api/song/hot', { params: { limit } })
export const apiSongNew = (limit = 8) => req.get('/api/song/new', { params: { limit } })
export const apiSongGet = id => req.get(`/api/song/${id}`)
export const apiSongPlay = id => req.post(`/api/song/play/${id}`)
export const apiSongSave = data => req.post('/api/song/save', data)
export const apiSongDelete = id => req.delete(`/api/song/${id}`)

// ---------- 歌单 ----------
export const apiPlaylistPage = params => req.get('/api/playlist/page', { params })
export const apiPlaylistGet = id => req.get(`/api/playlist/${id}`)
export const apiPlaylistSave = data => req.post('/api/playlist/save', data)
export const apiPlaylistDelete = id => req.delete(`/api/playlist/${id}`)
export const apiPlaylistSongAdd = data => req.post('/api/playlist/song/add', data)
export const apiPlaylistSongRemove = (playlist_id, song_id) => req.delete('/api/playlist/song', { params: { playlist_id, song_id } })

// ---------- 评论 ----------
export const apiCommentPage = params => req.get('/api/comment/page', { params })
export const apiCommentAdd = data => req.post('/api/comment/add', data)
export const apiCommentDelete = id => req.delete(`/api/comment/${id}`)
export const apiCommentLike = id => req.post(`/api/comment/like/${id}`)

// ---------- 收藏 ----------
export const apiCollectToggle = song_id => req.post(`/api/collect/${song_id}`)
export const apiCollectCheck = song_id => req.get(`/api/collect/check/${song_id}`)
export const apiCollectPage = params => req.get('/api/collect/page', { params })

// ---------- 轮播 ----------
export const apiBannerPage = params => req.get('/api/banner/page', { params })
export const apiBannerList = () => req.get('/api/banner/list')
export const apiBannerSave = data => req.post('/api/banner/save', data)
export const apiBannerDelete = id => req.delete(`/api/banner/${id}`)

// ---------- 统计 ----------
export const apiStatsOverview = () => req.get('/api/stats/overview')
