"""
Bob Format Implementation

Generates .md files for Bob IDE with plain markdown (no frontmatter for rules).
Bob supports both rules and skills, but this implementation focuses on rules
which are simpler markdown files without YAML frontmatter.
"""

from formats.base import BaseFormat, ProcessedRule


class BobFormat(BaseFormat):
    """
    Bob IDE format implementation (.md files).

    Bob uses .md files in .bob/rules/ directory with plain markdown content.
    Unlike other IDEs, Bob rules don't require YAML frontmatter - they are
    pure markdown instructions that Bob reads and applies based on file patterns.
    
    Bob supports two rule scopes:
    - Workspace rules: .bob/rules/ (project-specific)
    - Global rules: ~/.bob/rules/ (apply across all projects)
    
    This implementation generates workspace rules.
    """

    def get_format_name(self) -> str:
        """Return Bob format identifier."""
        return "bob"

    def get_file_extension(self) -> str:
        """Return Bob format file extension."""
        return ".md"

    def get_output_subpath(self) -> str:
        """Return Bob output subdirectory."""
        return ".bob/rules"

    def generate(self, rule: ProcessedRule, globs: str) -> str:
        """
        Generate Bob .md format with plain markdown (no frontmatter).

        Bob rules are simple markdown files that contain instructions.
        Bob automatically applies rules based on the files being edited.

        Args:
            rule: The processed rule to format
            globs: Glob patterns for file matching (included as comment for reference)

        Returns:
            Formatted .md content without YAML frontmatter
        """
        # Bob rules are plain markdown without frontmatter
        # Add metadata as markdown comments for reference
        lines = []
        
        # Add description as a comment
        if rule.description:
            lines.append(f"<!-- Description: {rule.description} -->")
        
        # Add file patterns as a comment for reference
        if not rule.always_apply:
            lines.append(f"<!-- Applies to: {globs} -->")
        else:
            lines.append("<!-- Applies to: All files -->")
        
        # Add version as a comment
        lines.append(f"<!-- Version: {self.version} -->")
        lines.append("")
        
        # Add the actual rule content
        lines.append(rule.content)
        
        return "\n".join(lines) + "\n"
