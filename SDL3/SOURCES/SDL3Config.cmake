# CMake package file for SDL 3 on OS/2 (RPM SDL3-devel)
get_filename_component(_sdl3_prefix "${CMAKE_CURRENT_LIST_DIR}/../../.." ABSOLUTE)
set(SDL3_INCLUDE_DIRS "${_sdl3_prefix}/include")
if(NOT TARGET SDL3::Headers)
  add_library(SDL3::Headers INTERFACE IMPORTED)
  set_target_properties(SDL3::Headers PROPERTIES
    INTERFACE_INCLUDE_DIRECTORIES "${SDL3_INCLUDE_DIRS}")
endif()
if(NOT TARGET SDL3::SDL3)
  add_library(SDL3::SDL3 INTERFACE IMPORTED)
  set_target_properties(SDL3::SDL3 PROPERTIES
    INTERFACE_LINK_LIBRARIES "SDL3::Headers;${_sdl3_prefix}/lib/sdl3.a"
    INTERFACE_COMPILE_OPTIONS "-mstackrealign")
endif()
set(SDL3_LIBRARIES SDL3::SDL3)
unset(_sdl3_prefix)
