CXX ?= g++
CXXFLAGS := -std=c++17 -Wall -Wextra -Werror -O2 -Iinclude
BUILD := build
.PHONY: all test clean
all: test
$(BUILD)/protocol_capabilities.o: src/core/protocol_capabilities.cpp include/ubridge/core/protocol_capabilities.hpp
	@mkdir -p $(dir $@)
	$(CXX) $(CXXFLAGS) -c $< -o $@
$(BUILD)/protocol_capabilities_test: tests/protocol_capabilities_test.cpp $(BUILD)/protocol_capabilities.o
	@mkdir -p $(dir $@)
	$(CXX) $(CXXFLAGS) $< $(BUILD)/protocol_capabilities.o -o $@
$(BUILD)/probe: src/probe_main.cpp $(BUILD)/protocol_capabilities.o
	@mkdir -p $(dir $@)
	$(CXX) $(CXXFLAGS) $< $(BUILD)/protocol_capabilities.o -o $@
test: $(BUILD)/protocol_capabilities_test $(BUILD)/probe
	./$(BUILD)/protocol_capabilities_test
clean:
	rm -rf $(BUILD)
