from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_webhook_body_workspace_scope import CreateWebhookBodyWorkspaceScope
from ..models.webhook_event_type import WebhookEventType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CreateWebhookBody")



@_attrs_define
class CreateWebhookBody:
    """ 
        Attributes:
            url (str):
            events (list[WebhookEventType]):
            description (None | str | Unset):
            workspace_scope (CreateWebhookBodyWorkspaceScope | Unset): Which workspaces' events this endpoint receives.
                `all` (the default): every workspace — your own and every sub-workspace's. `attached`: only the workspaces in
                `workspaceIds`; an empty list (or no list) is allowed and the endpoint then receives nothing until you attach
                one — e.g. a production endpoint that must never get staging's events. Omit it and it is implied: a
                `workspaceIds` list means `attached`, `null` or no list means `all`. `all` together with a `workspaceIds` list
                (or `attached` with `null`) is refused with `422 workspace_scope_conflict`. Example: attached.
            workspace_ids (list[str] | None | Unset): The workspaces this endpoint receives events from when
                `workspaceScope` is `attached`. Ids are the strings `GET /v1/workspaces` returns; your own workspace is your own
                workspace id (the dashboard shows it; an unknown id is answered with every valid one in `valid_values`). A list
                without `workspaceScope` means `attached`; omit it or send `null` to receive every workspace's events. An empty
                list is accepted only with `"workspaceScope": "attached"` (the endpoint receives nothing until you attach a
                workspace). Each id must be your own workspace or one of its sub-workspaces, otherwise `422 invalid_params` with
                `field: workspaceIds`; a deactivated sub-workspace is accepted and sends nothing until it is reactivated.
                Applies to account-level events, test events and replays too; pings are always sent. Set it with your own
                workspace's key, not with `X-Workspace-Id`. Example: ['2042'].
            api_version (str | Unset):  Example: 2026-04.
     """

    url: str
    events: list[WebhookEventType]
    description: None | str | Unset = UNSET
    workspace_scope: CreateWebhookBodyWorkspaceScope | Unset = UNSET
    workspace_ids: list[str] | None | Unset = UNSET
    api_version: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        url = self.url

        events = []
        for events_item_data in self.events:
            events_item = events_item_data.value
            events.append(events_item)



        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        workspace_scope: str | Unset = UNSET
        if not isinstance(self.workspace_scope, Unset):
            workspace_scope = self.workspace_scope.value


        workspace_ids: list[str] | None | Unset
        if isinstance(self.workspace_ids, Unset):
            workspace_ids = UNSET
        elif isinstance(self.workspace_ids, list):
            workspace_ids = self.workspace_ids


        else:
            workspace_ids = self.workspace_ids

        api_version = self.api_version


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "url": url,
            "events": events,
        })
        if description is not UNSET:
            field_dict["description"] = description
        if workspace_scope is not UNSET:
            field_dict["workspaceScope"] = workspace_scope
        if workspace_ids is not UNSET:
            field_dict["workspaceIds"] = workspace_ids
        if api_version is not UNSET:
            field_dict["apiVersion"] = api_version

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        url = d.pop("url")

        events = []
        _events = d.pop("events")
        for events_item_data in (_events):
            events_item = WebhookEventType(events_item_data)



            events.append(events_item)


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        _workspace_scope = d.pop("workspaceScope", UNSET)
        workspace_scope: CreateWebhookBodyWorkspaceScope | Unset
        if isinstance(_workspace_scope,  Unset):
            workspace_scope = UNSET
        else:
            workspace_scope = CreateWebhookBodyWorkspaceScope(_workspace_scope)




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


        api_version = d.pop("apiVersion", UNSET)

        create_webhook_body = cls(
            url=url,
            events=events,
            description=description,
            workspace_scope=workspace_scope,
            workspace_ids=workspace_ids,
            api_version=api_version,
        )


        create_webhook_body.additional_properties = d
        return create_webhook_body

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
