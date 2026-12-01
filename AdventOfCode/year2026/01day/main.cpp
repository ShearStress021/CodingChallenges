#include <print>
#include <fstream>
#include <string>
#include <vector>
#include <filesystem>
#include <unordered_map>
#include <algorithm>




std::vector<std::string> readText(const std::filesystem::path& p){
	std::ifstream f(p);
	if(!f){
		throw std::runtime_error("Error in file openning " + p.string());
	}

	std::string line{};
	std::vector<std::string> lines{};

	while(std::getline(f, line)){
		if(!line.empty() && line.back() == '\r') line.pop_back();
		lines.push_back(std::move(line));
	}
	return lines;
}

long long partOne(std::vector<std::string> &lines){
	std::unordered_map<long long, int> dict{};
	for (const auto& s: lines) ++dict[std::stoll(s)];
	

	std::vector<std::pair<long long, int>> items(dict.begin(), dict.end());

	std::sort(items.begin(), items.end(), [](const auto& a, const auto& b)
			{return a.second  > b.second;});

	long long product{1};
	for(int i{}; i < 3;i++){
		product *= items[i].first;

	}
	return product;
}

long long partTwo(std::vector<std::string> & lines){
	std::unordered_map<long long, int> dict{};
	for(const auto& s: lines) ++dict[std::stoll(s)];
	std::vector<std::pair<long long, int>> items(dict.begin(), dict.end());

	std::sort(items.begin(), items.end(), [](const auto& a, const auto& b)
			{return a.second < b.second;});

	long long product{1};
	for(int i{}; i < 3; i++) product *= items[i].first;
	return product;
}


int main(){
	std::vector<std::string> text = readText("01day/day1.txt");
	long long one = partOne(text);
	long long two = partTwo(text);
	std::println("part one: {}",one);
	std::println("part two: {}",two);
	return 0;
}
