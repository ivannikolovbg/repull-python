from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_webhook_body_status import UpdateWebhookBodyStatus
from ..models.webhook_event_type import WebhookEventType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateWebhookBody")



@_attrs_define
class UpdateWebhookBody:
    """ 
        Attributes:
            url (str | Unset):
            description (None | str | Unset):
            workspace_ids (list[str] | None | Unset): Only receive events from these workspaces (omit to leave unchanged).
                Ids are the strings `GET /v1/workspaces` returns; your own workspace is your own workspace id (the dashboard
                shows it; an unknown id is answered with every valid one in `valid_values`). Send `null` to go back to receiving
                every workspace's events (your own and every sub-workspace's). Each id must be your own workspace or one of its
                sub-workspaces, otherwise `422 invalid_params` with `field: workspaceIds`; a deactivated sub-workspace is
                accepted and sends nothing until it is reactivated. Applies to account-level events too. Test events and pings
                are always sent. Set it with your own workspace's key, not with `X-Workspace-Id`. Example: ['2042'].
            events (list[WebhookEventType] | Unset):
            status (UpdateWebhookBodyStatus | Unset):
     """

    url: str | Unset = UNSET
    description: None | str | Unset = UNSET
    workspace_ids: list[str] | None | Unset = UNSET
    events: list[WebhookEventType] | Unset = UNSET
    status: UpdateWebhookBodyStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        url = self.url

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        workspace_ids: list[str] | None | Unset
        if isinstance(self.workspace_ids, Unset):
            workspace_ids = UNSET
        elif isinstance(self.workspace_ids, list):
            workspace_ids = self.workspace_ids


        else:
            workspace_ids = self.workspace_ids

        events: list[str] | Unset = UNSET
        if not isinstance(self.events, Unset):
            events = []
            for events_item_data in self.events:
                events_item = events_item_data.value
                events.append(events_item)



        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if url is not UNSET:
            field_dict["url"] = url
        if description is not UNSET:
            field_dict["description"] = description
        if workspace_ids is not UNSET:
            field_dict["workspaceIds"] = workspace_ids
        if events is not UNSET:
            field_dict["events"] = events
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        url = d.pop("url", UNSET)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_workspace_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                workspace_ids_type_0 = cast(list[str], data)

                return workspace_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        workspace_ids = _parse_workspace_ids(d.pop("workspaceIds", UNSET))


        _events = d.pop("events", UNSET)
        events: list[WebhookEventType] | Unset = UNSET
        if _events is not UNSET:
            events = []
            for events_item_data in _events:
                events_item = WebhookEventType(events_item_data)



                events.append(events_item)


        _status = d.pop("status", UNSET)
        status: UpdateWebhookBodyStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = UpdateWebhookBodyStatus(_status)




        update_webhook_body = cls(
            url=url,
            description=description,
            workspace_ids=workspace_ids,
            events=events,
            status=status,
        )


        update_webhook_body.additional_properties = d
        return update_webhook_body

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
