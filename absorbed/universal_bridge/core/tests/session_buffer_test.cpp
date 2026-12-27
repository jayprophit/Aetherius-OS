#include "ubridge/core/realtime_buffer.hpp"
#include "ubridge/core/session_store.hpp"
#include <array>
#include <span>
#include <cassert>
#include <filesystem>
#include <fstream>
#include <iostream>
using namespace ubridge::core;
int main(){
  SpscRingBuffer<int,4> q; assert(q.try_push(10)); assert(q.try_push(20)); assert(q.try_push(30)); assert(q.try_push(40)); assert(!q.try_push(50));
  int v=0; assert(q.try_pop(v) && v==10); assert(q.try_pop(v) && v==20);
  int arr[3]={1,2,3}; (void)arr;
  std::array<int,2> out{}; std::array<int,2> in={7,8}; assert(q.try_push(std::span<const int>(in)) == 2);
  assert(q.try_pop(std::span<int>(out)) == 2); assert(out[0]==30 && out[1]==40);
  std::filesystem::path root = std::filesystem::temp_directory_path() / "ub_session_store_stage99";
  std::filesystem::remove_all(root);
  SessionStoreLimits lim; DurableSessionStore store(root, lim);
  CanonicalSession s; s.session_id="session-alpha"; s.source_id="fixture"; s.schema_version="1"; s.revision={3,4,5}; s.metadata["k"]="v"; s.parameters.push_back({"p1","mixer.volume",0.5,SyncPolicy::bidirectional});
  std::vector<Diagnostic> diags; assert(store.save(s, diags)); for (const auto& d : diags) assert(d.severity != DiagnosticSeverity::error);
  auto loaded = store.load("session-alpha"); assert(loaded.session.has_value()); assert(loaded.source==SessionLoadSource::current); assert(!loaded.recovered);
  assert(loaded.session->revision.daw==5); assert(loaded.session->parameters.size()==1); assert(loaded.session->metadata.at("k")=="v");
  auto missing = store.load("does-not-exist"); assert(!missing.session.has_value()); assert(missing.source==SessionLoadSource::none);
  // invalid/path-traversal session id must not escape root and must not load
  auto bad = store.load("../escape"); assert(!bad.session.has_value());
  std::filesystem::remove_all(root);
  std::cout<<"UB_SESSION_BUFFER_QUALIFIED\n"; return 0;
}
