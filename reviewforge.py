#!/usr/bin/env python3
"""
ReviewForge-CLI - 基于GLM-5.1的终端智能代码审查引擎
ReviewForge-CLI - Terminal AI Code Review Engine powered by GLM-5.1
"""

import sys
import os
import argparse
import json
import subprocess
from pathlib import Path
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass, field
from datetime import datetime
import re

# ANSI颜色代码
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

@dataclass
class ReviewComment:
    """代码审查评论"""
    file_path: str
    line_number: int
    severity: str  # info, warning, error, suggestion
    category: str  # style, security, performance, bug, best-practice
    message: str
    suggestion: Optional[str] = None
    code_snippet: Optional[str] = None

@dataclass
class ReviewResult:
    """审查结果"""
    file_path: str
    total_lines: int
    comments: List[ReviewComment] = field(default_factory=list)
    issues_count: Dict[str, int] = field(default_factory=dict)
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())

class GLMClient:
    """GLM-5.1 API客户端"""
    
    def __init__(self, api_key: Optional[str] = None, base_url: str = "https://open.bigmodel.cn/api/paas/v4"):
        self.api_key = api_key or os.environ.get("GLM_API_KEY", "")
        self.base_url = base_url
        
    def review_code(self, code_content: str, language: str, context: str = "") -> List[Dict]:
        """使用GLM-5.1进行代码审查"""
        if not self.api_key:
            return self._rule_based_review(code_content, language)
        
        try:
            import requests
            
            prompt = f"""你是专业的代码审查专家。请审查以下{language}代码，从以下几个方面进行检查：
1. 代码风格和规范
2. 潜在的安全漏洞
3. 性能问题
4. 潜在的bug
5. 最佳实践建议

代码内容:
```{language}
{code_content}
```

{context}

请以JSON格式返回审查结果，格式如下:
{{
    "comments": [
        {{
            "line_number": 行号,
            "severity": "info|warning|error|suggestion",
            "category": "style|security|performance|bug|best-practice",
            "message": "问题描述",
            "suggestion": "修改建议（可选）"
        }}
    ]
}}

只返回JSON，不要有其他内容。"""

            response = requests.post(
                f"{self.base_url}/chat/completions",
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": "glm-5-plus",
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.3,
                    "max_tokens": 2000
                },
                timeout=60
            )
            
            if response.status_code == 200:
                result = response.json()
                content = result.get("choices", [{}])[0].get("message", {}).get("content", "")
                return self._parse_glm_response(content)
            else:
                print(f"{Colors.YELLOW}API调用失败，切换到规则审查模式{Colors.ENDC}")
                return self._rule_based_review(code_content, language)
                
        except Exception as e:
            print(f"{Colors.YELLOW}GLM API调用异常: {e}，切换到规则审查模式{Colors.ENDC}")
            return self._rule_based_review(code_content, language)
    
    def _parse_glm_response(self, content: str) -> List[Dict]:
        """解析GLM响应"""
        try:
            # 尝试提取JSON
            json_match = re.search(r'\{[\s\S]*\}', content)
            if json_match:
                return json.loads(json_match.group()).get("comments", [])
        except:
            pass
        return []
    
    def _rule_based_review(self, code_content: str, language: str) -> List[Dict]:
        """基于规则的代码审查"""
        comments = []
        lines = code_content.split('\n')
        
        for i, line in enumerate(lines, 1):
            # 检测TODO/FIXME
            if re.search(r'(TODO|FIXME|HACK|XXX)', line, re.IGNORECASE):
                comments.append({
                    "line_number": i,
                    "severity": "info",
                    "category": "best-practice",
                    "message": "发现未完成的待办事项",
                    "suggestion": "确保TODO项目被完成或创建相关Issue跟踪"
                })
            
            # 检测硬编码密码/密钥
            if re.search(r'(password|secret|api_key|apikey|token)\s*=\s*["\'][^"\']{8,}["\']', line, re.IGNORECASE):
                comments.append({
                    "line_number": i,
                    "severity": "error",
                    "category": "security",
                    "message": "发现可能的硬编码敏感信息",
                    "suggestion": "使用环境变量或配置文件管理敏感信息"
                })
            
            # 检测长函数（超过50行提示）
            if language == "python" and line.strip().startswith("def ") and i + 50 < len(lines):
                comments.append({
                    "line_number": i,
                    "severity": "warning",
                    "category": "style",
                    "message": "函数可能过长，考虑拆分",
                    "suggestion": "建议将长函数拆分为更小的、单一职责的函数"
                })
            
            # 检测print语句（生产代码）
            if language in ["python", "javascript", "typescript"] and re.search(r'\bprint\s*\(', line):
                comments.append({
                    "line_number": i,
                    "severity": "info",
                    "category": "best-practice",
                    "message": "发现调试用的print语句",
                    "suggestion": "考虑使用日志框架替代print"
                })
            
            # 检测SQL注入风险
            if re.search(r'(execute|query|cursor\.execute)\s*\(.*\+', line, re.IGNORECASE):
                comments.append({
                    "line_number": i,
                    "severity": "error",
                    "category": "security",
                    "message": "可能的SQL注入风险",
                    "suggestion": "使用参数化查询替代字符串拼接"
                })
            
            # 检测eval使用
            if re.search(r'\beval\s*\(', line):
                comments.append({
                    "line_number": i,
                    "severity": "error",
                    "category": "security",
                    "message": "使用eval可能存在安全风险",
                    "suggestion": "避免使用eval，考虑更安全的替代方案"
                })
            
            # 检测未使用的变量
            if re.match(r'^\s*_\w+\s*=', line):
                comments.append({
                    "line_number": i,
                    "severity": "info",
                    "category": "style",
                    "message": "变量以下划线开头但被赋值",
                    "suggestion": "如果变量确实未使用，可以直接不赋值"
                })
            
            # 检测过长的行
            if len(line) > 120:
                comments.append({
                    "line_number": i,
                    "severity": "info",
                    "category": "style",
                    "message": f"代码行过长（{len(line)}字符）",
                    "suggestion": "建议将长行拆分为多行以提高可读性"
                })
        
        return comments

class GitManager:
    """Git管理器"""
    
    @staticmethod
    def is_git_repo(path: str = ".") -> bool:
        """检查是否为Git仓库"""
        try:
            result = subprocess.run(
                ["git", "rev-parse", "--is-inside-work-tree"],
                cwd=path,
                capture_output=True,
                text=True
            )
            return result.returncode == 0
        except:
            return False
    
    @staticmethod
    def get_diff(repo_path: str = ".", staged: bool = False) -> str:
        """获取代码差异"""
        try:
            cmd = ["git", "diff"]
            if staged:
                cmd.append("--cached")
            
            result = subprocess.run(
                cmd,
                cwd=repo_path,
                capture_output=True,
                text=True
            )
            return result.stdout
        except Exception as e:
            return ""
    
    @staticmethod
    def get_staged_files(repo_path: str = ".") -> List[str]:
        """获取暂存的文件列表"""
        try:
            result = subprocess.run(
                ["git", "diff", "--cached", "--name-only"],
                cwd=repo_path,
                capture_output=True,
                text=True
            )
            return [f.strip() for f in result.stdout.strip().split('\n') if f.strip()]
        except:
            return []
    
    @staticmethod
    def get_modified_files(repo_path: str = ".") -> List[str]:
        """获取已修改的文件列表"""
        try:
            result = subprocess.run(
                ["git", "diff", "--name-only"],
                cwd=repo_path,
                capture_output=True,
                text=True
            )
            return [f.strip() for f in result.stdout.strip().split('\n') if f.strip()]
        except:
            return []
    
    @staticmethod
    def get_file_content(file_path: str, staged: bool = False) -> Optional[str]:
        """获取文件内容"""
        try:
            cmd = ["git", "show"]
            if staged:
                cmd.append(f":{file_path}")
            else:
                cmd.append(f"HEAD:{file_path}")
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True
            )
            if result.returncode == 0:
                return result.stdout
        except:
            pass
        return None

class CodeReviewer:
    """代码审查器"""
    
    # 支持的编程语言
    SUPPORTED_LANGUAGES = {
        '.py': 'python',
        '.js': 'javascript',
        '.ts': 'typescript',
        '.jsx': 'javascript',
        '.tsx': 'typescript',
        '.java': 'java',
        '.c': 'c',
        '.cpp': 'cpp',
        '.h': 'c',
        '.hpp': 'cpp',
        '.go': 'go',
        '.rs': 'rust',
        '.rb': 'ruby',
        '.php': 'php',
        '.swift': 'swift',
        '.kt': 'kotlin',
        '.scala': 'scala',
        '.cs': 'csharp',
        '.vue': 'vue',
        '.svelte': 'svelte',
        '.md': 'markdown',
        '.json': 'json',
        '.yaml': 'yaml',
        '.yml': 'yaml',
        '.xml': 'xml',
        '.sql': 'sql',
        '.sh': 'bash',
        '.bash': 'bash',
        '.zsh': 'zsh',
    }
    
    def __init__(self, glm_client: GLMClient):
        self.glm_client = glm_client
        self.results: List[ReviewResult] = []
    
    def get_language(self, file_path: str) -> str:
        """根据文件扩展名获取语言"""
        ext = Path(file_path).suffix.lower()
        return self.SUPPORTED_LANGUAGES.get(ext, 'unknown')
    
    def review_file(self, file_path: str, content: str) -> ReviewResult:
        """审查单个文件"""
        language = self.get_language(file_path)
        result = ReviewResult(
            file_path=file_path,
            total_lines=len(content.split('\n'))
        )
        
        if language == 'unknown':
            return result
        
        # 调用GLM进行审查
        comments_data = self.glm_client.review_code(content, language)
        
        for comment_data in comments_data:
            comment = ReviewComment(
                file_path=file_path,
                line_number=comment_data.get('line_number', 1),
                severity=comment_data.get('severity', 'info'),
                category=comment_data.get('category', 'best-practice'),
                message=comment_data.get('message', ''),
                suggestion=comment_data.get('suggestion')
            )
            result.comments.append(comment)
            
            # 统计问题数量
            severity = comment.severity
            result.issues_count[severity] = result.issues_count.get(severity, 0) + 1
        
        self.results.append(result)
        return result
    
    def review_diff(self, diff_content: str) -> List[ReviewResult]:
        """审查Git差异"""
        results = []
        current_file = None
        current_content = []
        current_line = 0
        
        for line in diff_content.split('\n'):
            if line.startswith('diff --git'):
                # 处理前一个文件
                if current_file and current_content:
                    content = '\n'.join(current_content)
                    result = self.review_file(current_file, content)
                    results.append(result)
                
                # 提取文件名
                match = re.search(r'b/(.+)', line)
                current_file = match.group(1) if match else None
                current_content = []
                current_line = 0
                
            elif line.startswith('@@'):
                # 解析行号
                match = re.search(r'\+(\d+)', line)
                if match:
                    current_line = int(match.group(1))
                    
            elif line.startswith('+') and not line.startswith('+++'):
                # 添加行内容
                current_content.append(line[1:])
                
            elif line.startswith(' ') or line.startswith('-'):
                current_line += 1
        
        # 处理最后一个文件
        if current_file and current_content:
            content = '\n'.join(current_content)
            result = self.review_file(current_file, content)
            results.append(result)
        
        return results

class TUIRenderer:
    """TUI渲染器"""
    
    @staticmethod
    def print_header(title: str):
        """打印标题"""
        print(f"\n{Colors.CYAN}{Colors.BOLD}{'=' * 60}{Colors.ENDC}")
        print(f"{Colors.CYAN}{Colors.BOLD}  {title}{Colors.ENDC}")
        print(f"{Colors.CYAN}{Colors.BOLD}{'=' * 60}{Colors.ENDC}\n")
    
    @staticmethod
    def print_result(result: ReviewResult):
        """打印审查结果"""
        print(f"\n{Colors.BLUE}{Colors.BOLD}📄 {result.file_path}{Colors.ENDC}")
        print(f"   总行数: {result.total_lines} | ")
        
        if not result.comments:
            print(f"   {Colors.GREEN}✅ 未发现问题{Colors.ENDC}")
            return
        
        # 按严重程度排序
        severity_order = {'error': 0, 'warning': 1, 'suggestion': 2, 'info': 3}
        sorted_comments = sorted(result.comments, key=lambda x: severity_order.get(x.severity, 4))
        
        for comment in sorted_comments:
            TUIRenderer.print_comment(comment)
        
        # 打印统计
        TUIRenderer.print_stats(result.issues_count)
    
    @staticmethod
    def print_comment(comment: ReviewComment):
        """打印单个评论"""
        severity_colors = {
            'error': Colors.RED,
            'warning': Colors.YELLOW,
            'suggestion': Colors.CYAN,
            'info': Colors.BLUE
        }
        
        severity_icons = {
            'error': '🔴',
            'warning': '🟡',
            'suggestion': '💡',
            'info': 'ℹ️'
        }
        
        color = severity_colors.get(comment.severity, Colors.ENDC)
        icon = severity_icons.get(comment.severity, '•')
        
        print(f"\n  {color}{icon} 第{comment.line_number}行 [{comment.severity.upper()}] [{comment.category}]{Colors.ENDC}")
        print(f"  {Colors.WHITE}{comment.message}{Colors.ENDC}")
        
        if comment.suggestion:
            print(f"  {Colors.GREEN}💡 建议: {comment.suggestion}{Colors.ENDC}")
    
    @staticmethod
    def print_stats(issues_count: Dict[str, int]):
        """打印统计信息"""
        if not issues_count:
            return
        
        print(f"\n  {Colors.BOLD}📊 问题统计:{Colors.ENDC}")
        
        if 'error' in issues_count:
            print(f"    {Colors.RED}🔴 错误: {issues_count['error']}{Colors.ENDC}")
        if 'warning' in issues_count:
            print(f"    {Colors.YELLOW}🟡 警告: {issues_count['warning']}{Colors.ENDC}")
        if 'suggestion' in issues_count:
            print(f"    {Colors.CYAN}💡 建议: {issues_count['suggestion']}{Colors.ENDC}")
        if 'info' in issues_count:
            print(f"    {Colors.BLUE}ℹ️ 信息: {issues_count['info']}{Colors.ENDC}")
    
    @staticmethod
    def print_summary(results: List[ReviewResult]):
        """打印总结"""
        total_files = len(results)
        total_comments = sum(len(r.comments) for r in results)
        
        total_errors = sum(r.issues_count.get('error', 0) for r in results)
        total_warnings = sum(r.issues_count.get('warning', 0) for r in results)
        total_suggestions = sum(r.issues_count.get('suggestion', 0) for r in results)
        
        print(f"\n{Colors.CYAN}{Colors.BOLD}{'=' * 60}{Colors.ENDC}")
        print(f"{Colors.CYAN}{Colors.BOLD}  📊 审查总结{Colors.ENDC}")
        print(f"{Colors.CYAN}{Colors.BOLD}{'=' * 60}{Colors.ENDC}")
        print(f"\n  审查文件数: {total_files}")
        print(f"  发现问题数: {total_comments}")
        print(f"\n  {Colors.RED}🔴 错误: {total_errors}{Colors.ENDC}")
        print(f"  {Colors.YELLOW}🟡 警告: {total_warnings}{Colors.ENDC}")
        print(f"  {Colors.CYAN}💡 建议: {total_suggestions}{Colors.ENDC}")
        
        if total_errors == 0 and total_warnings == 0:
            print(f"\n  {Colors.GREEN}🎉 代码质量良好！{Colors.ENDC}")
        elif total_errors == 0:
            print(f"\n  {Colors.GREEN}👍 没有严重问题！{Colors.ENDC}")
        else:
            print(f"\n  {Colors.RED}⚠️ 请修复上述错误后再合并{Colors.ENDC}")
        
        print()

class ReviewForgeCLI:
    """ReviewForge-CLI 主程序"""
    
    def __init__(self):
        self.glm_client = GLMClient()
        self.reviewer = CodeReviewer(self.glm_client)
        self.git_manager = GitManager()
    
    def run(self, args):
        """运行程序"""
        TUIRenderer.print_header("🔍 ReviewForge-CLI - 智能代码审查引擎")
        print(f"  Powered by GLM-5.1 | 零依赖设计\n")
        
        # 检查是否为Git仓库
        if not self.git_manager.is_git_repo(args.path):
            print(f"{Colors.RED}❌ 错误: 目录不是Git仓库{Colors.ENDC}")
            return 1
        
        # 获取代码差异
        diff_content = self.git_manager.get_diff(args.path, args.staged)
        
        if not diff_content:
            print(f"{Colors.YELLOW}⚠️  没有发现代码变更{Colors.ENDC}")
            return 0
        
        # 审查代码
        print(f"{Colors.CYAN}🔍 正在进行代码审查...{Colors.ENDC}\n")
        
        results = self.reviewer.review_diff(diff_content)
        
        # 显示结果
        for result in results:
            TUIRenderer.print_result(result)
        
        # 显示总结
        TUIRenderer.print_summary(results)
        
        # 保存报告
        if args.output:
            self.save_report(results, args.output)
            print(f"{Colors.GREEN}✅ 报告已保存至: {args.output}{Colors.ENDC}\n")
        
        return 0
    
    def save_report(self, results: List[ReviewResult], output_path: str):
        """保存审查报告"""
        report = {
            "timestamp": datetime.now().isoformat(),
            "total_files": len(results),
            "results": []
        }
        
        for result in results:
            report["results"].append({
                "file": result.file_path,
                "total_lines": result.total_lines,
                "issues_count": result.issues_count,
                "comments": [
                    {
                        "line": c.line_number,
                        "severity": c.severity,
                        "category": c.category,
                        "message": c.message,
                        "suggestion": c.suggestion
                    }
                    for c in result.comments
                ]
            })
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=2)

def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description="ReviewForge-CLI - 基于GLM-5.1的终端智能代码审查引擎",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    parser.add_argument(
        '-p', '--path',
        default='.',
        help='Git仓库路径 (默认: 当前目录)'
    )
    
    parser.add_argument(
        '-s', '--staged',
        action='store_true',
        help='审查已暂存的变更 (git add 的文件)'
    )
    
    parser.add_argument(
        '-o', '--output',
        help='保存审查报告到指定文件'
    )
    
    parser.add_argument(
        '--api-key',
        help='GLM API密钥 (也可以通过 GLM_API_KEY 环境变量设置)'
    )
    
    parser.add_argument(
        '-v', '--version',
        action='version',
        version='ReviewForge-CLI v1.0.0'
    )
    
    args = parser.parse_args()
    
    # 设置API密钥
    if args.api_key:
        os.environ['GLM_API_KEY'] = args.api_key
    
    # 运行
    cli = ReviewForgeCLI()
    sys.exit(cli.run(args))

if __name__ == '__main__':
    main()
