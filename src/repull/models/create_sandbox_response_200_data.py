from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.create_sandbox_response_200_data_counts import CreateSandboxResponse200DataCounts





T = TypeVar("T", bound="CreateSandboxResponse200Data")



@_attrs_define
class CreateSandboxResponse200Data:
    """ 
        Attributes:
            workspace_id (str | Unset): Send it as `X-Workspace-Id` with your own API key to read the sandbox. Example:
                87655.
            name (str | Unset):  Example: Acme Rentals (demo sandbox).
            is_demo (bool | Unset): Always true. Every write to the sandbox is refused with `403 sandbox_read_only`.
            created_at (datetime.datetime | Unset):
            counts (CreateSandboxResponse200DataCounts | Unset):
            usage (str | Unset): How to call the sandbox, in one sentence.
            created (bool | Unset):
     """

    workspace_id: str | Unset = UNSET
    name: str | Unset = UNSET
    is_demo: bool | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    counts: CreateSandboxResponse200DataCounts | Unset = UNSET
    usage: str | Unset = UNSET
    created: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_sandbox_response_200_data_counts import CreateSandboxResponse200DataCounts
        workspace_id = self.workspace_id

        name = self.name

        is_demo = self.is_demo

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        counts: dict[str, Any] | Unset = UNSET
        if not isinstance(self.counts, Unset):
            counts = self.counts.to_dict()

        usage = self.usage

        created = self.created


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if workspace_id is not UNSET:
            field_dict["workspaceId"] = workspace_id
        if name is not UNSET:
            field_dict["name"] = name
        if is_demo is not UNSET:
            field_dict["isDemo"] = is_demo
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if counts is not UNSET:
            field_dict["counts"] = counts
        if usage is not UNSET:
            field_dict["usage"] = usage
        if created is not UNSET:
            field_dict["created"] = created

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_sandbox_response_200_data_counts import CreateSandboxResponse200DataCounts
        d = dict(src_dict)
        workspace_id = d.pop("workspaceId", UNSET)

        name = d.pop("name", UNSET)

        is_demo = d.pop("isDemo", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)




        _counts = d.pop("counts", UNSET)
        counts: CreateSandboxResponse200DataCounts | Unset
        if isinstance(_counts,  Unset):
            counts = UNSET
        else:
            counts = CreateSandboxResponse200DataCounts.from_dict(_counts)




        usage = d.pop("usage", UNSET)

        created = d.pop("created", UNSET)

        create_sandbox_response_200_data = cls(
            workspace_id=workspace_id,
            name=name,
            is_demo=is_demo,
            created_at=created_at,
            counts=counts,
            usage=usage,
            created=created,
        )


        create_sandbox_response_200_data.additional_properties = d
        return create_sandbox_response_200_data

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
