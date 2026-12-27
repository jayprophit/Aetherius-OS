#include "ubridge/core/sync_guard.hpp"
#include <cassert>
#include <iostream>
using namespace ubridge::core;
int main(){
 SyncRequest r; r.expected={1,2,3}; r.actual={1,2,3}; r.user_approved=true; r.backup_verified=true;
 auto ok=authorize_sync(r); assert(ok.may_execute && ok.diagnostics.empty() && ok.conflicts.empty());
 r.expected.session=4; auto stale=authorize_sync(r); assert(!stale.may_execute);
 bool f=false; for(auto&d:stale.diagnostics) if(d.code=="stale_revision") f=true; assert(f);
 r.expected.session=1; r.backup_verified=false; auto b=authorize_sync(r); assert(!b.may_execute);
 f=false; for(auto&d:b.diagnostics) if(d.code=="backup_required") f=true; assert(f);
 r.backup_verified=true; r.user_approved=false; auto a=authorize_sync(r); assert(!a.may_execute);
 f=false; for(auto&d:a.diagnostics) if(d.code=="approval_required") f=true; assert(f);
 r.user_approved=true; r.hardware_changes={{"track:1","volume","1.0","0.8",SyncPolicy::hardware_authoritative}};
 r.daw_changes={{"track:1","volume","1.0","0.5",SyncPolicy::daw_authoritative}};
 auto c=authorize_sync(r); assert(!c.may_execute && c.conflicts.size()==1);
 f=false; for(auto&d:c.diagnostics) if(d.code=="unresolved_conflict") f=true; assert(f);
 std::cout<<"UB_SYNC_GUARD_QUALIFIED\n"; return 0;}
