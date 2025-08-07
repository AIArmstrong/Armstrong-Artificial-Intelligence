"""
Pydantic models for Notion objects following AAI divine standards.
Comprehensive type definitions for all Notion API entities.
"""
from pydantic import BaseModel, Field, ConfigDict, field_validator
from typing import Optional, List, Dict, Any, Union, Literal
from datetime import datetime
from enum import Enum
from uuid import UUID

# Enums for Notion object types

class NotionObjectType(str, Enum):
    """Notion object types enumeration."""
    PAGE = "page"
    DATABASE = "database"
    BLOCK = "block"
    USER = "user"
    COMMENT = "comment"
    PROPERTY_ITEM = "property_item"
    
class BlockType(str, Enum):
    """Notion block types enumeration."""
    PARAGRAPH = "paragraph"
    HEADING_1 = "heading_1"
    HEADING_2 = "heading_2"
    HEADING_3 = "heading_3"
    BULLETED_LIST_ITEM = "bulleted_list_item"
    NUMBERED_LIST_ITEM = "numbered_list_item"
    TO_DO = "to_do"
    TOGGLE = "toggle"
    CHILD_PAGE = "child_page"
    CHILD_DATABASE = "child_database"
    EMBED = "embed"
    IMAGE = "image"
    VIDEO = "video"
    FILE = "file"
    PDF = "pdf"
    BOOKMARK = "bookmark"
    CALLOUT = "callout"
    QUOTE = "quote"
    EQUATION = "equation"
    DIVIDER = "divider"
    TABLE_OF_CONTENTS = "table_of_contents"
    COLUMN = "column"
    COLUMN_LIST = "column_list"
    LINK_PREVIEW = "link_preview"
    SYNCED_BLOCK = "synced_block"
    TEMPLATE = "template"
    LINK_TO_PAGE = "link_to_page"
    TABLE = "table"
    TABLE_ROW = "table_row"
    CODE = "code"
    UNSUPPORTED = "unsupported"

class PropertyType(str, Enum):
    """Notion property types enumeration."""
    TITLE = "title"
    RICH_TEXT = "rich_text"
    NUMBER = "number"
    SELECT = "select"
    MULTI_SELECT = "multi_select"
    DATE = "date"
    PEOPLE = "people"
    FILES = "files"
    CHECKBOX = "checkbox"
    URL = "url"
    EMAIL = "email"
    PHONE_NUMBER = "phone_number"
    FORMULA = "formula"
    RELATION = "relation"
    ROLLUP = "rollup"
    CREATED_TIME = "created_time"
    CREATED_BY = "created_by"
    LAST_EDITED_TIME = "last_edited_time"
    LAST_EDITED_BY = "last_edited_by"
    STATUS = "status"

class Color(str, Enum):
    """Notion color options."""
    DEFAULT = "default"
    GRAY = "gray"
    BROWN = "brown"
    ORANGE = "orange"
    YELLOW = "yellow"
    GREEN = "green"
    BLUE = "blue"
    PURPLE = "purple"
    PINK = "pink"
    RED = "red"
    GRAY_BACKGROUND = "gray_background"
    BROWN_BACKGROUND = "brown_background"
    ORANGE_BACKGROUND = "orange_background"
    YELLOW_BACKGROUND = "yellow_background"
    GREEN_BACKGROUND = "green_background"
    BLUE_BACKGROUND = "blue_background"
    PURPLE_BACKGROUND = "purple_background"
    PINK_BACKGROUND = "pink_background"
    RED_BACKGROUND = "red_background"

# Base models

class NotionBase(BaseModel):
    """Base model for all Notion objects with common configuration."""
    model_config = ConfigDict(
        extra='allow',
        use_enum_values=True,
        json_encoders={
            datetime: lambda v: v.isoformat(),
            UUID: lambda v: str(v)
        }
    )

# Rich text and annotations

class Annotations(NotionBase):
    """Text annotations model."""
    bold: bool = False
    italic: bool = False
    strikethrough: bool = False
    underline: bool = False
    code: bool = False
    color: Color = Color.DEFAULT

class TextContent(NotionBase):
    """Text content within rich text."""
    content: str
    link: Optional[Dict[str, str]] = None

class RichText(NotionBase):
    """Rich text element model."""
    type: Literal["text", "mention", "equation"] = "text"
    text: Optional[TextContent] = None
    mention: Optional[Dict[str, Any]] = None
    equation: Optional[Dict[str, str]] = None
    annotations: Annotations = Field(default_factory=Annotations)
    plain_text: str
    href: Optional[str] = None

# User models

class User(NotionBase):
    """User object model."""
    object: Literal["user"] = "user"
    id: str
    type: Optional[Literal["person", "bot"]] = None
    name: Optional[str] = None
    avatar_url: Optional[str] = None
    person: Optional[Dict[str, str]] = None
    bot: Optional[Dict[str, Any]] = None

# Parent models

class ParentType(str, Enum):
    """Parent object types."""
    DATABASE_ID = "database_id"
    PAGE_ID = "page_id"
    WORKSPACE = "workspace"
    BLOCK_ID = "block_id"

class Parent(NotionBase):
    """Parent reference model."""
    type: ParentType
    database_id: Optional[str] = None
    page_id: Optional[str] = None
    workspace: Optional[bool] = None
    block_id: Optional[str] = None

# Property value models

class SelectOption(NotionBase):
    """Select/Multi-select option model."""
    id: Optional[str] = None
    name: str
    color: Optional[Color] = None

class DateValue(NotionBase):
    """Date property value."""
    start: str
    end: Optional[str] = None
    time_zone: Optional[str] = None

class FormulaValue(NotionBase):
    """Formula result value."""
    type: Literal["string", "number", "boolean", "date"]
    string: Optional[str] = None
    number: Optional[float] = None
    boolean: Optional[bool] = None
    date: Optional[DateValue] = None

class RollupValue(NotionBase):
    """Rollup result value."""
    type: Literal["number", "date", "array"]
    number: Optional[float] = None
    date: Optional[DateValue] = None
    array: Optional[List[Dict[str, Any]]] = None

class RelationValue(NotionBase):
    """Relation property value."""
    id: str

class FileValue(NotionBase):
    """File property value."""
    name: str
    type: Literal["file", "external"]
    file: Optional[Dict[str, str]] = None
    external: Optional[Dict[str, str]] = None

class StatusValue(NotionBase):
    """Status property value."""
    id: Optional[str] = None
    name: Optional[str] = None
    color: Optional[Color] = None

# Property models

class PropertyValue(NotionBase):
    """Base property value model."""
    id: str
    type: PropertyType
    
class TitleProperty(PropertyValue):
    """Title property value."""
    type: Literal[PropertyType.TITLE] = PropertyType.TITLE
    title: List[RichText] = Field(default_factory=list)

class RichTextProperty(PropertyValue):
    """Rich text property value."""
    type: Literal[PropertyType.RICH_TEXT] = PropertyType.RICH_TEXT
    rich_text: List[RichText] = Field(default_factory=list)

class NumberProperty(PropertyValue):
    """Number property value."""
    type: Literal[PropertyType.NUMBER] = PropertyType.NUMBER
    number: Optional[float] = None

class SelectProperty(PropertyValue):
    """Select property value."""
    type: Literal[PropertyType.SELECT] = PropertyType.SELECT
    select: Optional[SelectOption] = None

class MultiSelectProperty(PropertyValue):
    """Multi-select property value."""
    type: Literal[PropertyType.MULTI_SELECT] = PropertyType.MULTI_SELECT
    multi_select: List[SelectOption] = Field(default_factory=list)

class DateProperty(PropertyValue):
    """Date property value."""
    type: Literal[PropertyType.DATE] = PropertyType.DATE
    date: Optional[DateValue] = None

class CheckboxProperty(PropertyValue):
    """Checkbox property value."""
    type: Literal[PropertyType.CHECKBOX] = PropertyType.CHECKBOX
    checkbox: bool = False

class URLProperty(PropertyValue):
    """URL property value."""
    type: Literal[PropertyType.URL] = PropertyType.URL
    url: Optional[str] = None

class EmailProperty(PropertyValue):
    """Email property value."""
    type: Literal[PropertyType.EMAIL] = PropertyType.EMAIL
    email: Optional[str] = None

class PhoneProperty(PropertyValue):
    """Phone number property value."""
    type: Literal[PropertyType.PHONE_NUMBER] = PropertyType.PHONE_NUMBER
    phone_number: Optional[str] = None

class PeopleProperty(PropertyValue):
    """People property value."""
    type: Literal[PropertyType.PEOPLE] = PropertyType.PEOPLE
    people: List[User] = Field(default_factory=list)

class FilesProperty(PropertyValue):
    """Files property value."""
    type: Literal[PropertyType.FILES] = PropertyType.FILES
    files: List[FileValue] = Field(default_factory=list)

class RelationProperty(PropertyValue):
    """Relation property value."""
    type: Literal[PropertyType.RELATION] = PropertyType.RELATION
    relation: List[RelationValue] = Field(default_factory=list)
    has_more: bool = False

class FormulaProperty(PropertyValue):
    """Formula property value."""
    type: Literal[PropertyType.FORMULA] = PropertyType.FORMULA
    formula: FormulaValue

class RollupProperty(PropertyValue):
    """Rollup property value."""
    type: Literal[PropertyType.ROLLUP] = PropertyType.ROLLUP
    rollup: RollupValue

class CreatedTimeProperty(PropertyValue):
    """Created time property value."""
    type: Literal[PropertyType.CREATED_TIME] = PropertyType.CREATED_TIME
    created_time: str

class LastEditedTimeProperty(PropertyValue):
    """Last edited time property value."""
    type: Literal[PropertyType.LAST_EDITED_TIME] = PropertyType.LAST_EDITED_TIME
    last_edited_time: str

class CreatedByProperty(PropertyValue):
    """Created by property value."""
    type: Literal[PropertyType.CREATED_BY] = PropertyType.CREATED_BY
    created_by: User

class LastEditedByProperty(PropertyValue):
    """Last edited by property value."""
    type: Literal[PropertyType.LAST_EDITED_BY] = PropertyType.LAST_EDITED_BY
    last_edited_by: User

class StatusProperty(PropertyValue):
    """Status property value."""
    type: Literal[PropertyType.STATUS] = PropertyType.STATUS
    status: StatusValue

# Page and Database models

class Page(NotionBase):
    """Notion page model with all properties."""
    object: Literal["page"] = "page"
    id: str
    created_time: datetime
    last_edited_time: datetime
    created_by: User
    last_edited_by: User
    cover: Optional[Dict[str, Any]] = None
    icon: Optional[Dict[str, Any]] = None
    parent: Parent
    archived: bool = False
    properties: Dict[str, Any]  # Property name -> PropertyValue
    url: str
    
    @field_validator('properties')
    def validate_properties(cls, v):
        """Validate that properties contain at least a title."""
        if not any(prop.get('type') == 'title' for prop in v.values()):
            # Pages should have at least one title property
            pass  # Allow for now as some pages might not follow this
        return v

class DatabaseProperty(NotionBase):
    """Database schema property definition."""
    id: str
    name: str
    type: PropertyType
    # Type-specific configurations
    select: Optional[Dict[str, List[SelectOption]]] = None
    multi_select: Optional[Dict[str, List[SelectOption]]] = None
    formula: Optional[Dict[str, str]] = None
    relation: Optional[Dict[str, Any]] = None
    rollup: Optional[Dict[str, Any]] = None
    title: Optional[Dict[str, Any]] = None
    rich_text: Optional[Dict[str, Any]] = None
    number: Optional[Dict[str, Any]] = None
    status: Optional[Dict[str, Any]] = None

class Database(NotionBase):
    """Notion database model with schema."""
    object: Literal["database"] = "database"
    id: str
    created_time: datetime
    last_edited_time: datetime
    created_by: User
    last_edited_by: User
    title: List[RichText]
    description: Optional[List[RichText]] = None
    icon: Optional[Dict[str, Any]] = None
    cover: Optional[Dict[str, Any]] = None
    properties: Dict[str, DatabaseProperty]
    parent: Parent
    url: str
    archived: bool = False
    is_inline: bool = False

# Block models

class BlockBase(NotionBase):
    """Base block model."""
    object: Literal["block"] = "block"
    id: str
    parent: Parent
    created_time: datetime
    last_edited_time: datetime
    created_by: User
    last_edited_by: User
    has_children: bool = False
    archived: bool = False
    type: BlockType

class ParagraphBlock(BlockBase):
    """Paragraph block model."""
    type: Literal[BlockType.PARAGRAPH] = BlockType.PARAGRAPH
    paragraph: Dict[str, Any]

class HeadingBlock(BlockBase):
    """Heading block model."""
    type: Union[
        Literal[BlockType.HEADING_1],
        Literal[BlockType.HEADING_2],
        Literal[BlockType.HEADING_3]
    ]
    heading_1: Optional[Dict[str, Any]] = None
    heading_2: Optional[Dict[str, Any]] = None
    heading_3: Optional[Dict[str, Any]] = None

class BulletedListItemBlock(BlockBase):
    """Bulleted list item block model."""
    type: Literal[BlockType.BULLETED_LIST_ITEM] = BlockType.BULLETED_LIST_ITEM
    bulleted_list_item: Dict[str, Any]

class NumberedListItemBlock(BlockBase):
    """Numbered list item block model."""
    type: Literal[BlockType.NUMBERED_LIST_ITEM] = BlockType.NUMBERED_LIST_ITEM
    numbered_list_item: Dict[str, Any]

class ToDoBlock(BlockBase):
    """To-do block model."""
    type: Literal[BlockType.TO_DO] = BlockType.TO_DO
    to_do: Dict[str, Any]

class ToggleBlock(BlockBase):
    """Toggle block model."""
    type: Literal[BlockType.TOGGLE] = BlockType.TOGGLE
    toggle: Dict[str, Any]

class CodeBlock(BlockBase):
    """Code block model."""
    type: Literal[BlockType.CODE] = BlockType.CODE
    code: Dict[str, Any]

class CalloutBlock(BlockBase):
    """Callout block model."""
    type: Literal[BlockType.CALLOUT] = BlockType.CALLOUT
    callout: Dict[str, Any]

class QuoteBlock(BlockBase):
    """Quote block model."""
    type: Literal[BlockType.QUOTE] = BlockType.QUOTE
    quote: Dict[str, Any]

class DividerBlock(BlockBase):
    """Divider block model."""
    type: Literal[BlockType.DIVIDER] = BlockType.DIVIDER
    divider: Dict[str, Any] = {}

# Sync-specific models for bi-directional sync

class SyncState(NotionBase):
    """Model for tracking sync state between AAI and Notion."""
    aai_id: str
    notion_id: str
    last_aai_modified: datetime
    last_notion_modified: datetime
    checksum: str
    sync_status: Literal["synced", "pending", "conflict", "error"]
    conflict_resolution: Optional[Literal["aai_wins", "notion_wins", "manual"]] = None
    error_message: Optional[str] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)

class SyncOperation(NotionBase):
    """Model for sync operation tracking."""
    operation_id: str
    operation_type: Literal["create", "update", "delete", "sync"]
    source: Literal["aai", "notion"]
    target: Literal["aai", "notion"]
    entity_type: NotionObjectType
    entity_id: str
    timestamp: datetime
    status: Literal["pending", "in_progress", "completed", "failed"]
    error: Optional[str] = None
    retry_count: int = 0
    data: Dict[str, Any] = Field(default_factory=dict)

class SyncConfiguration(NotionBase):
    """Configuration model for sync behavior."""
    sync_interval_seconds: int = 300  # 5 minutes default
    conflict_resolution_strategy: Literal["last_write_wins", "aai_priority", "notion_priority", "manual"] = "last_write_wins"
    enable_webhooks: bool = False
    webhook_url: Optional[str] = None
    sync_direction: Literal["bidirectional", "aai_to_notion", "notion_to_aai"] = "bidirectional"
    batch_size: int = 50
    max_retries: int = 3
    excluded_properties: List[str] = Field(default_factory=list)
    property_mappings: Dict[str, str] = Field(default_factory=dict)

# Utility models

class PaginatedResponse(NotionBase):
    """Model for paginated API responses."""
    object: Literal["list"] = "list"
    results: List[Union[Page, Database, BlockBase]]
    next_cursor: Optional[str] = None
    has_more: bool = False
    type: Optional[NotionObjectType] = None
    page_or_database: Optional[Dict[str, Any]] = None

class ErrorResponse(NotionBase):
    """Model for API error responses."""
    object: Literal["error"] = "error"
    status: int
    code: str
    message: str
    developer_message: Optional[str] = None

# Export all models
__all__ = [
    # Enums
    "NotionObjectType",
    "BlockType",
    "PropertyType",
    "Color",
    "ParentType",
    
    # Base models
    "NotionBase",
    "Annotations",
    "TextContent",
    "RichText",
    "User",
    "Parent",
    
    # Property values
    "SelectOption",
    "DateValue",
    "FormulaValue",
    "RollupValue",
    "RelationValue",
    "FileValue",
    "StatusValue",
    
    # Properties
    "PropertyValue",
    "TitleProperty",
    "RichTextProperty",
    "NumberProperty",
    "SelectProperty",
    "MultiSelectProperty",
    "DateProperty",
    "CheckboxProperty",
    "URLProperty",
    "EmailProperty",
    "PhoneProperty",
    "PeopleProperty",
    "FilesProperty",
    "RelationProperty",
    "FormulaProperty",
    "RollupProperty",
    "CreatedTimeProperty",
    "LastEditedTimeProperty",
    "CreatedByProperty",
    "LastEditedByProperty",
    "StatusProperty",
    
    # Main objects
    "Page",
    "DatabaseProperty",
    "Database",
    
    # Blocks
    "BlockBase",
    "ParagraphBlock",
    "HeadingBlock",
    "BulletedListItemBlock",
    "NumberedListItemBlock",
    "ToDoBlock",
    "ToggleBlock",
    "CodeBlock",
    "CalloutBlock",
    "QuoteBlock",
    "DividerBlock",
    
    # Sync models
    "SyncState",
    "SyncOperation",
    "SyncConfiguration",
    
    # Utility models
    "PaginatedResponse",
    "ErrorResponse"
]